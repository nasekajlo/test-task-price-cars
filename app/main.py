from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse
import logging
from openai import RateLimitError

from .schemas.price_car import PriceCarRequest, PriceCarResponse, ErrorResponse
from .utils.llm_extractor import extract_make_model
from .tools.pricing import get_car_price, UnknownCarError
from .settings import settings


app = FastAPI(title="Price My Car API", version="1.0.0")

logger = logging.getLogger("price-my-car")
if not logger.handlers:
	handler = logging.StreamHandler()
	formatter = logging.Formatter("%(asctime)s %(levelname)s %(name)s: %(message)s")
	handler.setFormatter(formatter)
	logger.addHandler(handler)
logger.setLevel(getattr(logging, settings.log_level.upper(), logging.INFO))


@app.get("/health", response_model=dict)
def health() -> dict:
	"""Liveness probe endpoint."""
	return {"status": "ok"}


@app.post(
	"/price-car",
	response_model=PriceCarResponse,
	responses={
		400: {"model": ErrorResponse},
		422: {"model": ErrorResponse},
		500: {"model": ErrorResponse},
	},
)
def price_car(payload: PriceCarRequest) -> PriceCarResponse:
	"""Extract make/model via LLM and return estimated price."""
	try:
		make_model = extract_make_model(payload.title, payload.description)
	except RateLimitError as e:
		logger.exception("LLM quota exceeded")
		raise HTTPException(status_code=429, detail="LLM quota exceeded. Check your plan and billing.")
	except Exception as e:
		logger.exception("LLM extraction failed")
		raise HTTPException(status_code=400, detail="Could not extract make/model from the listing")

	make = (make_model.get("make") or "").strip().title()
	model = (make_model.get("model") or "").strip()

	if not make or not model:
		raise HTTPException(status_code=400, detail="Could not extract make/model from the listing")

	try:
		price = get_car_price(make, model)
	except UnknownCarError as e:
		raise HTTPException(status_code=422, detail=str(e)) from e
	except Exception as e:
		raise HTTPException(status_code=500, detail="Pricing tool failed") from e

	return PriceCarResponse(make=make, model=model, price=price)


@app.exception_handler(HTTPException)
def http_exception_handler(_, exc: HTTPException):
	"""Normalize HTTP exceptions to JSON structure."""
	return JSONResponse(status_code=exc.status_code, content={"detail": exc.detail})


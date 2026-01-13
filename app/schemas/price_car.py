from pydantic import BaseModel, Field


class PriceCarRequest(BaseModel):
	"""Input payload for car pricing."""
	title: str = Field(..., description="Listing title")
	description: str = Field(..., description="Listing description")


class PriceCarResponse(BaseModel):
	"""Successful response with extracted entities and price."""
	make: str
	model: str
	price: int


class ErrorResponse(BaseModel):
	"""Error response with message."""
	detail: str


"""LLM-only extraction of car make and model from listing text."""
import json
from typing import Dict

from openai import OpenAI

from ..settings import settings
from ..prompts.vehicle_extraction import SYSTEM_PROMPT, FEW_SHOT_MESSAGES


def extract_make_model(title: str, description: str) -> Dict[str, str]:
	"""
	Extract make and model using OpenAI. Raises ValueError on failure.
	"""
	client = OpenAI(api_key=settings.openai_api_key, timeout=settings.llm_timeout_seconds)
	user_prompt = (
		"Extract the make and model of the car from the following Craigslist-style ad.\n"
		f"Title: {title}\n"
		f"Description: {description}\n"
		'Respond in JSON: {"make": "...", "model": "..."}'
	)
	messages = [{"role": "system", "content": SYSTEM_PROMPT}, *FEW_SHOT_MESSAGES, {"role": "user", "content": user_prompt}]
	resp = client.chat.completions.create(
		model=settings.llm_model,
		messages=messages,
		response_format={"type": "json_object"},
		temperature=0,
	)
	content = resp.choices[0].message.content
	data = json.loads(content)
	make = str(data.get("make", "")).strip()
	model = str(data.get("model", "")).strip()
	if not make or not model:
		raise ValueError("LLM did not return valid make/model")
	return {"make": make, "model": model}


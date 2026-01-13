from typing import Dict, Tuple


class UnknownCarError(ValueError):
	"""Raised when the car combination is unknown to the pricing tool."""
	pass


_PRICE_TABLE: Dict[Tuple[str, str], int] = {
	("Honda", "Accord"): 4750,
	("Honda", "Civic"): 4200,
	("Toyota", "Camry"): 5000,
	("Toyota", "Corolla"): 4500,
	("Ford", "Focus"): 3800,
	("Ford", "F-150"): 12000,
	("BMW", "3-Series"): 9500,
	("Subaru", "Outback"): 7200,
	("Nissan", "Altima"): 4300,
	("Chevrolet", "Impala"): 4100,
}


def get_car_price(make: str, model: str) -> int:
	"""Return estimated market price for a given make and model."""
	if not make or not model:
		raise UnknownCarError("Missing make or model")
	key = (make.strip().title(), model.strip())
	if key not in _PRICE_TABLE:
		raise UnknownCarError(f"Unknown car combination: {key[0]} {key[1]}")
	return _PRICE_TABLE[key]


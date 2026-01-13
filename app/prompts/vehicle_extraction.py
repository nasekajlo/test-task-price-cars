SYSTEM_PROMPT = (
	"You are an expert at extracting vehicle entities from free-form ads. "
	"Return only valid minified JSON with keys 'make' and 'model'. "
	"Capitalize make and model properly. Map aliases like 'Chevy'->'Chevrolet', 'VW'->'Volkswagen'. "
	"Do not include year, trim, mileage, or extra fields."
)

FEW_SHOT_MESSAGES = [
	{
		"role": "user",
		"content": (
			"Extract the make and model of the car from the following Craigslist-style ad.\n"
			"Title: 2007 Honda Accord — great condition, runs smooth!\n"
			"Description: Selling my reliable Honda Accord. 2007 model, clean interior, AC works, 120k miles. No accidents.\n"
			'Respond in JSON: {"make": "...", "model": "..."}'
		),
	},
	{
		"role": "assistant",
		"content": '{"make":"Honda","model":"Accord"}',
	},
	{
		"role": "user",
		"content": (
			"Extract the make and model of the car from the following Craigslist-style ad.\n"
			"Title: 2012 Toyota Camry LE, one owner\n"
			"Description: Clean title, well maintained. New tires. Drives great.\n"
			'Respond in JSON: {"make": "...", "model": "..."}'
		),
	},
	{
		"role": "assistant",
		"content": '{"make":"Toyota","model":"Camry"}',
	},
	{
		"role": "user",
		"content": (
			"Extract the make and model of the car from the following Craigslist-style ad.\n"
			"Title: 2016 Chevy Impala LTZ fully loaded\n"
			"Description: Excellent condition, garage kept.\n"
			'Respond in JSON: {"make": "...", "model": "..."}'
		),
	},
	{
		"role": "assistant",
		"content": '{"make":"Chevrolet","model":"Impala"}',
	},
	{
		"role": "user",
		"content": (
			"Extract the make and model of the car from the following Craigslist-style ad.\n"
			"Title: 2018 VW Golf TSI\n"
			"Description: Great commuter, low miles.\n"
			'Respond in JSON: {"make": "...", "model": "..."}'
		),
	},
	{
		"role": "assistant",
		"content": '{"make":"Volkswagen","model":"Golf"}',
	},
]

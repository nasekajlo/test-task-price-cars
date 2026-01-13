## Price My Car - Quick Start

### Run

- Docker
  - Create `.env` next to `docker-compose.yml` with `OPENAI_API_KEY=...`
  - Build and run:
    ```bash
    docker compose up --build
    ```
  - App: `http://127.0.0.1:8000`

- Local
  - Python 3.11+
  - Install deps:
    ```bash
    # Windows
    python -m venv .venv && .venv\Scripts\activate
    pip install -r requirements.txt

    # Linux
    python3 -m venv .venv && source .venv/bin/activate
    pip install -r requirements.txt
    ```
  - Set env and start:
    ```bash
    # Windows
    setx OPENAI_API_KEY "sk-..."  # then open a new terminal
    uvicorn app.main:app --reload

    # Linux (current shell)
    export OPENAI_API_KEY="sk-..."
    uvicorn app.main:app --reload
    ```
  - App: `http://127.0.0.1:8000`

### Health

- GET `http://127.0.0.1:8000/health` → `{"status":"ok"}`

### Pricing Endpoint

- POST `http://127.0.0.1:8000/price-car`
- Body:
  ```json
  {
    "title": "2007 Honda Accord — great condition, runs smooth!",
    "description": "Selling my reliable Honda Accord. 2007 model, clean interior, AC works, 120k miles. No accidents."
  }
  ```
- Success (example):
  ```json
  { "make": "Honda", "model": "Accord", "price": 4750 }
  ```
- Errors:
  - 400: Could not extract make/model
  - 422: Unknown car combination
  - 429: LLM quota exceeded

### Notes

- Default model: `gpt-4o-mini` (can be changed via env `LLM_MODEL` or `app/settings.py`).
- Interactive docs: `http://127.0.0.1:8000/docs`.


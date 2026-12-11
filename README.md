# loggen-assistent

Learning project: Python/FastAPI API and understanding genAI. For now, it reads an export from Loggen, my health-tracking app, and lets Claude answer questions about it.

Later I will run local LLMs for writing and reading data directly.

I come from TypeScript/Node. Expect learning-project code, not production code.

All code is written by me, with Claude on the side as guide.


## Run

`.env` in the project root:

```
ANTHROPIC_API_KEY=sk-ant-...
DATA_MAPPE=data-eksempel
```

```
uv run fastapi dev src/loggen_assistent/main.py
uv run pytest
uv run ruff check .
```

Docker:

```
docker build -t loggen-assistent .
docker run --rm -p 8000:8000 --env-file .env loggen-assistent
```
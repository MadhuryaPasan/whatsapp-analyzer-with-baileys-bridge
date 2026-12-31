# WhatsApp API

The FastAPI application accepts incoming text and returns a reply for "hello"
(case insensitive, with surrounding whitespace ignored). Other text returns
a null reply.

## Installation on Windows

## Run locally

From this folder in PowerShell

    uv sync
    uv run python main.py

Open http://127.0.0.1:8000/docs for the interactive API.

POST /api/v1/messages/incoming with JSON

    {"text": "hello"}

The response is

    {"reply": "hello", "delay_seconds": 2.0}

GET /api/v1/health reports application health.
## Configuration

Copy `.env.example` to `.env` to override the defaults in `app/core/config.py`.
Environment variables with the `APP_` prefix take precedence over `.env`.
The API title, version, environment, route prefix, host and port are configurable.
`APP_HOST` and `APP_PORT` control the Uvicorn server when started with
`uv run python main.py`. The default address is `127.0.0.1:8000`.
If you launch Uvicorn directly, pass its `--host` and `--port` options yourself.

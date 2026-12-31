# WhatsApp API

The FastAPI application accepts incoming text and returns a reply for "hello"
(case insensitive, with surrounding whitespace ignored). Other text returns
a null reply.

## Installation on Windows

Install [uv](https://docs.astral.sh/uv/getting-started/installation/) and [Node.js LTS](https://nodejs.org/en/download). Node.js includes npm. This project requires Python 3.11+ and Node.js 20+. uv can install a compatible Python for you.

In PowerShell, install uv with

~~~powershell
winget install --id astral-sh.uv -e
~~~

Install Node.js from the linked download page, then open a new PowerShell window. Check the tools

~~~powershell
uv --version
node --version
npm.cmd --version
~~~

From the project folder, install the Python and Node dependencies

~~~powershell
uv python install 3.13
uv sync
Set-Location baileys-bridge
npm.cmd ci
Set-Location ..
~~~

uv uses `pyproject.toml` and `uv.lock`. npm uses `baileys-bridge/package.json` and `package-lock.json`, including the `baileys` dependency. Run `npm.cmd ci` again when setting up a fresh checkout.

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

## Tests

    uv run pytest -q

## Structure

- main.py creates the application.
- app/api/v1 contains HTTP routes.
- app/core contains shared exception handling.
- app/modules/messages contains Pydantic models and reply logic.
- baileys-bridge contains the Node.js process that forwards WhatsApp text to FastAPI.

## Configuration

Copy `.env.example` to `.env` to override the defaults in `app/core/config.py`.
Environment variables with the `APP_` prefix take precedence over `.env`.
The API title, version, environment, route prefix, host and port are configurable.
`APP_HOST` and `APP_PORT` control the Uvicorn server when started with
`uv run python main.py`. The default address is `127.0.0.1:8000`.
If you launch Uvicorn directly, pass its `--host` and `--port` options yourself.
If you change `APP_API_PREFIX`, update `PYTHON_API_URL` for the Node bridge to match.

Set `APP_REPLY_DELAY_SECONDS` in `.env` to change the pause before the bridge
sends a reply. The default is 2 seconds and the accepted range is 0–60 seconds.
Restart FastAPI after changing the setting. A delay cannot guarantee that an
account stays active or make automated messaging compliant with WhatsApp rules.

For responsible messaging, obtain consent, honor opt-outs, avoid unsolicited
messages, and offer a human handoff. Consider the official WhatsApp Business
Platform for production use and follow its messaging policies.

## Run the WhatsApp bridge

Start FastAPI in one terminal using `uv run python main.py`.
In a second terminal, from the project folder, run

    Set-Location baileys-bridge
    npm.cmd ci
    npm.cmd start

Scan the terminal QR code using WhatsApp's Linked devices screen. Send
`hello` from another WhatsApp account to the linked account. The bridge
forwards the text to FastAPI and sends its reply to the same conversation.
Other messages receive no reply. The local session is stored in
`baileys-bridge/session/` and is excluded from Git.

The default API URL is `http://127.0.0.1:8000/api/v1/messages/incoming`.
Set `PYTHON_API_URL` in the bridge process environment to override it.
No database is configured. Live WhatsApp pairing requires a linked account.

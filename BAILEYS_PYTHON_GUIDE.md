# Connecting Baileys to Python

Baileys is a Node.js library. This project runs it as a separate process and
uses HTTP to pass messages to FastAPI. The Python service decides what to reply
with, and the bridge sends the reply to the original WhatsApp chat.

## Install the tools and dependencies

On Windows, install [uv](https://docs.astral.sh/uv/getting-started/installation/) and [Node.js LTS](https://nodejs.org/en/download). Node.js includes npm. The project requires Python 3.11+ and Node.js 20+. uv can download Python.

Install uv in PowerShell

~~~powershell
winget install --id astral-sh.uv -e
~~~

After installing Node.js and uv, open a new PowerShell window and check

~~~powershell
uv --version
node --version
npm.cmd --version
~~~

From the project folder, install dependencies

~~~powershell
uv python install 3.13
uv sync
Set-Location baileys-bridge
npm.cmd ci
Set-Location ..
~~~

`uv sync` uses the Python dependency lockfile `uv.lock`. `npm.cmd ci` installs Baileys and the other Node dependencies from `baileys-bridge/package-lock.json`. Both commands create local dependency environments.

## Run the existing bridge

Install uv, Python 3.11 or newer, and Node.js 20 or newer. From the project
folder in PowerShell, start the API in the first terminal.

```powershell
uv sync
uv run python main.py
```

In a second terminal, start the bridge from the same project folder.

```powershell
Set-Location baileys-bridge
npm.cmd ci
npm.cmd start
```

Use WhatsApp's Linked devices screen to scan the QR code shown in the terminal.
Send `hello` from another account. The current Python handler returns `hello`.
Other messages return no reply. Both processes must remain running.

The bridge defaults to `http://127.0.0.1:8000/api/v1/messages/incoming`.
If the API address changes, set `PYTHON_API_URL` in the bridge terminal before
starting it.

```powershell
$env:PYTHON_API_URL = "http://127.0.0.1:8123/api/v1/messages/incoming"
npm.cmd start
```

The API accepts a JSON body such as `{"text":"hello"}` and returns
`{"reply":"hello","delay_seconds":2.0}`. The bridge waits for the configured
delay before sending the reply. Set `APP_REPLY_DELAY_SECONDS` in `.env` and
restart FastAPI to change it. You can test the API independently at
[Swagger UI](http://127.0.0.1:8000/docs).

## Other connection options

### HTTP from Node to FastAPI

This is the current approach. Node receives messages and calls the Python
endpoint. It works well when Python owns the application logic and the bridge
runs alongside it. Each process can be restarted separately.

### HTTP from Python to Node

The Node process can also expose an HTTP endpoint for sending messages. Python
can call it with an HTTP client such as `httpx`. This is useful if Python needs
to initiate messages independently of an incoming event. This endpoint is not
implemented in the current bridge.

### Standard input and output

Python can start a Node subprocess and exchange newline-delimited JSON over
its pipes. This avoids an HTTP endpoint between the processes, but Python must
manage the child process and read its output continuously. Keep diagnostic
logs on standard error so they do not mix with JSON messages.

### Message queue

For multiple workers or independently deployed services, the bridge can publish
events to a message queue and Python can consume them. This adds infrastructure
and requires handling retries and duplicate events. The project does not use a
queue today.

## References

- [Baileys documentation](https://baileys.wiki/)
- [Baileys repository](https://github.com/WhiskeySockets/Baileys)
- [FastAPI documentation](https://fastapi.tiangolo.com/)

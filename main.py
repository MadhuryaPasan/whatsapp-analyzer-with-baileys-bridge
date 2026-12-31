"""Create the FastAPI application and start the local server."""

from fastapi import FastAPI
from app.api.v1.router import router
from app.core.config import settings
from app.core.exceptions import install_exception_handlers

app = FastAPI(title=settings.name, version=settings.version)
install_exception_handlers(app)
app.include_router(router, prefix=settings.api_prefix)


if __name__ == "__main__":
    import uvicorn

    # Use the host and port from the application settings.
    uvicorn.run(app, host=settings.host, port=settings.port)

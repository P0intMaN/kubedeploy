"""Entrypoint for the kubedeploy application"""

from fastapi import FastAPI
from kubedeploy import __version__

app = FastAPI(
    title="kubedeploy",
    description="Automated build discovery and deploy for kubernetes.",
    version=__version__,
)


@app.get("/")
async def root() -> dict[str, str]:
    """Return app version"""
    return {"message": "kubedeploy is running ", "version": __version__}


@app.get("/healthz")
async def healthz() -> dict[str, str]:
    """Liveness probe endpoint for kubernetes"""
    return {"status": "ok"}

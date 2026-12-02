"""ASGI app. Plain FastAPI: runs under CPython (tests, Render fallback) and on Workers."""

from fastapi import FastAPI

app = FastAPI()


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}

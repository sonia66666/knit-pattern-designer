"""FastAPI application entry point."""

from fastapi import FastAPI

app = FastAPI(
    title="Knit Pattern Designer API",
    description="API for hand-knitting pattern design and yarn selection.",
    version="0.1.0",
)


@app.get("/health", tags=["system"])
def health_check() -> dict[str, str]:
    """Report that the API process is responding."""
    return {"status": "ok"}

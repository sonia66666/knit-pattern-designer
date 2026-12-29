"""FastAPI application entry point."""

from fastapi import FastAPI

from app.api.patterns import router as patterns_router

app = FastAPI(
    title="Knit Pattern Service",
    description="Microservice for hand-knitting pattern data.",
    version="0.1.0",
)

app.include_router(patterns_router)


@app.get("/health", tags=["system"])
def health_check() -> dict[str, str]:
    """Report that the API process is responding."""
    return {"status": "ok"}

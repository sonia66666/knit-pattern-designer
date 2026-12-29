"""FastAPI entry point for the yarn catalog service."""

from fastapi import FastAPI

app = FastAPI(
    title="Yarn Catalog Service",
    description="API for the yarn catalog and color matching.",
    version="0.1.0",
)


@app.get("/health", tags=["system"])
def health_check() -> dict[str, str]:
    """Report that the API process is responding."""
    return {"status": "ok"}

"""HTTP endpoints for validating knitting patterns."""

from fastapi import APIRouter
from pydantic import BaseModel

from app.schemas.pattern import PatternDefinition

router = APIRouter(prefix="/patterns", tags=["patterns"])


class PatternValidationResult(BaseModel):
    """Summary returned after a pattern passes validation."""

    valid: bool = True
    name: str
    width: int
    height: int
    used_color_count: int


@router.post("/validate", response_model=PatternValidationResult)
def validate_pattern(pattern: PatternDefinition) -> PatternValidationResult:
    """Validate the grid and summarize its dimensions and used colors."""
    used_colors = {
        color_id for row in pattern.rows for color_id in row if color_id is not None
    }
    return PatternValidationResult(
        name=pattern.name,
        width=pattern.width,
        height=pattern.height,
        used_color_count=len(used_colors),
    )

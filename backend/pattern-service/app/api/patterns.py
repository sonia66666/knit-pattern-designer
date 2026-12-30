"""HTTP endpoints for validating knitting patterns."""

from uuid import UUID, uuid4

from fastapi import APIRouter, status
from pydantic import BaseModel

from app.schemas.pattern import PatternDefinition, PatternProject

router = APIRouter(prefix="/patterns", tags=["patterns"])

# Temporary storage for the initial project creation endpoint.
projects: dict[UUID, PatternProject] = {}


@router.post("", response_model=PatternProject, status_code=status.HTTP_201_CREATED)
def create_pattern(pattern: PatternDefinition) -> PatternProject:
    """Create a project in the current process's memory."""
    project = PatternProject(id=uuid4(), **pattern.model_dump())
    projects[project.id] = project
    return project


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

"""Validated data model for a colorwork pattern grid."""

from re import fullmatch
from typing import Self
from uuid import UUID

from pydantic import BaseModel, Field, field_validator, model_validator


class PatternDefinition(BaseModel):
    """A rectangular grid whose cells reference colors in its palette."""

    name: str = Field(min_length=1, max_length=100)
    width: int = Field(ge=1, le=200)
    height: int = Field(ge=1, le=200)
    palette: dict[str, str] = Field(min_length=1)
    rows: list[list[str | None]]

    @field_validator("name")
    @classmethod
    def strip_name(cls, name: str) -> str:
        name = name.strip()
        if not name:
            raise ValueError("Pattern name cannot be blank")
        return name

    @field_validator("palette")
    @classmethod
    def validate_palette(cls, palette: dict[str, str]) -> dict[str, str]:
        for color_id, hex_color in palette.items():
            if not fullmatch(r"[a-zA-Z0-9_-]{1,32}", color_id):
                raise ValueError(f"Invalid palette color ID: {color_id}")
            if not fullmatch(r"#[0-9a-fA-F]{6}", hex_color):
                raise ValueError(f"Invalid HEX color for {color_id}: {hex_color}")
        return palette

    @model_validator(mode="after")
    def validate_grid(self) -> Self:
        if len(self.rows) != self.height:
            raise ValueError("Row count must match pattern height")
        for row_index, row in enumerate(self.rows):
            if len(row) != self.width:
                raise ValueError(f"Row {row_index} must contain exactly {self.width} cells")
            for color_id in row:
                if color_id is not None and color_id not in self.palette:
                    raise ValueError(f"Unknown palette color ID: {color_id}")
        return self


class PatternProject(PatternDefinition):
    """A pattern project with its server-assigned identifier."""

    id: UUID

from typing import Literal
from pydantic import BaseModel, Field


class ExecutionPlan(BaseModel):
    destinations: list[
        Literal[
            "student",
            "academic",
            "finance",
            "hostel",
            "faq",
        ]
    ] = Field(
        description="List of specialist agents required."
    )
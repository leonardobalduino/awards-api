from typing import Any

from pydantic import BaseModel, Field


class IntervalEntry(BaseModel):
    producer: str = Field(..., description="Name of the producer", examples=["Producer A"])
    interval: int = Field(..., description="Interval between wins", examples=[10])
    previousWin: int = Field(..., description="Year of the previous win", examples=[2000])
    followingWin: int = Field(..., description="Year of the following win", examples=[2010])


class IntervalResponse(BaseModel):
    min: list[IntervalEntry]
    max: list[IntervalEntry]

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "IntervalResponse":
        return cls(
            min=[IntervalEntry(**item) for item in data.get("min", [])],
            max=[IntervalEntry(**item) for item in data.get("max", [])],
        )

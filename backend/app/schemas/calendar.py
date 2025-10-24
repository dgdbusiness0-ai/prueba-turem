from pydantic import BaseModel
from datetime import date


class OutfitEventCreate(BaseModel):
    outfit_id: int
    date: date
    status: str = "planned"


class OutfitEventOut(OutfitEventCreate):
    id: int

    class Config:
        from_attributes = True

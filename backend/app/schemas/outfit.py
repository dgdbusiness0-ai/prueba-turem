from pydantic import BaseModel
from typing import Optional


class OutfitCreate(BaseModel):
    top_id: Optional[int] = None
    bottom_id: Optional[int] = None
    layers_id: Optional[int] = None
    shoes_id: Optional[int] = None
    accessories: Optional[str] = None
    style: Optional[str] = None
    occasion: Optional[str] = None


class OutfitOut(OutfitCreate):
    id: int

    class Config:
        from_attributes = True


class OutfitSuggestion(OutfitCreate):
    score: Optional[float] = None

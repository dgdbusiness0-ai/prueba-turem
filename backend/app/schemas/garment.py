from pydantic import BaseModel
from typing import Optional


class GarmentBase(BaseModel):
    name: str
    type: str
    dominant_color: Optional[str] = None
    brand: Optional[str] = None
    season: Optional[str] = None
    formality: Optional[str] = None
    pattern: Optional[str] = None


class GarmentCreate(GarmentBase):
    pass


class GarmentOut(GarmentBase):
    id: int
    image_url: Optional[str] = None
    thumb_url: Optional[str] = None
    is_catalog: bool = False

    class Config:
        from_attributes = True

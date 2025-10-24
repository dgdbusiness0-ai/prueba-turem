from sqlalchemy import Column, Integer, String, ForeignKey, DateTime, Boolean
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from ..db.base import Base


class Garment(Base):
    __tablename__ = "garments"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), index=True, nullable=True)
    source = Column(String, default="wardrobe")  # wardrobe or catalog

    name = Column(String, nullable=False)
    type = Column(String, nullable=False)  # shirt, pants, jacket, etc.
    dominant_color = Column(String, nullable=True)
    brand = Column(String, nullable=True)
    season = Column(String, nullable=True)  # spring, summer, fall, winter
    formality = Column(String, nullable=True)  # casual, formal, sporty
    pattern = Column(String, nullable=True)  # solid, striped, plaid, print

    image_url = Column(String, nullable=True)
    thumb_url = Column(String, nullable=True)

    is_catalog = Column(Boolean, default=False)

    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    user = relationship("User", backref="garments")

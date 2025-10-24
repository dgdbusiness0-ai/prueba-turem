from sqlalchemy import Column, Integer, String, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from ..db.base import Base


class Outfit(Base):
    __tablename__ = "outfits"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), index=True, nullable=False)

    top_id = Column(Integer, ForeignKey("garments.id", ondelete="SET NULL"), nullable=True)
    bottom_id = Column(Integer, ForeignKey("garments.id", ondelete="SET NULL"), nullable=True)
    layers_id = Column(Integer, ForeignKey("garments.id", ondelete="SET NULL"), nullable=True)
    shoes_id = Column(Integer, ForeignKey("garments.id", ondelete="SET NULL"), nullable=True)

    accessories = Column(String, nullable=True)  # comma-separated IDs for simplicity in MVP

    style = Column(String, nullable=True)
    occasion = Column(String, nullable=True)

    created_at = Column(DateTime(timezone=True), server_default=func.now())

    user = relationship("User", backref="outfits")
    top = relationship("Garment", foreign_keys=[top_id])
    bottom = relationship("Garment", foreign_keys=[bottom_id])
    layers = relationship("Garment", foreign_keys=[layers_id])
    shoes = relationship("Garment", foreign_keys=[shoes_id])

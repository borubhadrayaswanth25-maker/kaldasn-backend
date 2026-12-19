from sqlalchemy import Column, Integer, String, Float, Boolean, Text
from app.database import Base


class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(200), nullable=False)
    description = Column(Text, nullable=True)
    price = Column(Float, nullable=False)
    category = Column(String(100), nullable=True)
    image_url = Column(String(500), nullable=True)
    model_url = Column(String(500), nullable=True)   # .glb / .obj file URL
    in_stock = Column(Boolean, default=True)
    material = Column(String(100), nullable=True)    # e.g. PLA, PETG, ABS
    color_options = Column(Text, nullable=True)      # JSON string of available colors
    significance = Column(Text, nullable=True)       # "The significance" poetic copy
    specs = Column(Text, nullable=True)              # JSON string of spec key-value pairs

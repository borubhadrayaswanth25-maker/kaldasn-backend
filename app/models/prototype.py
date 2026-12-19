from sqlalchemy import Column, Integer, String, Text, DateTime
from sqlalchemy.sql import func
from app.database import Base


class PrototypeRequest(Base):
    __tablename__ = "prototype_requests"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(200), nullable=False)
    email = Column(String(200), nullable=False)
    phone = Column(String(20), nullable=True)
    company = Column(String(200), nullable=True)
    description = Column(Text, nullable=False)
    image_paths = Column(Text, nullable=True)   # JSON array of uploaded file paths
    status = Column(String(50), default="received")  # received, reviewing, quoted, in_progress, delivered
    created_at = Column(DateTime(timezone=True), server_default=func.now())

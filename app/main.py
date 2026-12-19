from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pathlib import Path

from app.config import settings
from app.database import engine
from app.models import product, order, prototype   # registers all models with Base
from app.database import Base
from app.routers import products, orders, prototypes

# Create all tables on startup
Base.metadata.create_all(bind=engine)

# Ensure upload directory exists
Path(settings.UPLOAD_DIR).mkdir(parents=True, exist_ok=True)

app = FastAPI(
    title="KALDASN API",
    description="Backend for KALDASN 3D printing e-commerce platform",
    version="1.0.0",
)

# CORS — allow the React dev server and production frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Serve uploaded files (images, 3D models) as static assets
app.mount("/uploads", StaticFiles(directory=settings.UPLOAD_DIR), name="uploads")

# Routers
app.include_router(products.router, prefix="/api/v1")
app.include_router(orders.router, prefix="/api/v1")
app.include_router(prototypes.router, prefix="/api/v1")


@app.get("/")
def root():
    return {"message": "KALDASN API is running", "docs": "/docs"}


@app.get("/health")
def health():
    return {"status": "ok"}

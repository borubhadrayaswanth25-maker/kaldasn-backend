import json
import os
from pathlib import Path

from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, Form, status
from sqlalchemy.orm import Session
from typing import List, Optional

from app.database import get_db
from app.models.prototype import PrototypeRequest
from app.schemas.prototype import PrototypeRequestOut
from app.config import settings

router = APIRouter(prefix="/prototypes", tags=["prototypes"])

UPLOAD_DIR = Path(settings.UPLOAD_DIR) / "prototypes"
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

ALLOWED_EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp", ".pdf"}
MAX_FILE_SIZE_MB = 10


@router.post("/", response_model=PrototypeRequestOut, status_code=status.HTTP_201_CREATED)
async def submit_prototype(
    name: str = Form(...),
    email: str = Form(...),
    phone: Optional[str] = Form(None),
    company: Optional[str] = Form(None),
    description: str = Form(...),
    images: List[UploadFile] = File(default=[]),
    db: Session = Depends(get_db),
):
    saved_paths = []

    for image in images:
        ext = Path(image.filename).suffix.lower()
        if ext not in ALLOWED_EXTENSIONS:
            raise HTTPException(status_code=400, detail=f"File type {ext} not allowed")

        content = await image.read()
        if len(content) > MAX_FILE_SIZE_MB * 1024 * 1024:
            raise HTTPException(status_code=400, detail="File too large (max 10MB)")

        filename = f"{name.replace(' ', '_')}_{image.filename}"
        file_path = UPLOAD_DIR / filename
        with open(file_path, "wb") as f:
            f.write(content)
        saved_paths.append(str(file_path))

    request = PrototypeRequest(
        name=name,
        email=email,
        phone=phone,
        company=company,
        description=description,
        image_paths=json.dumps(saved_paths),
    )
    db.add(request)
    db.commit()
    db.refresh(request)
    return request


@router.get("/{request_id}", response_model=PrototypeRequestOut)
def get_prototype_request(request_id: int, db: Session = Depends(get_db)):
    req = db.query(PrototypeRequest).filter(PrototypeRequest.id == request_id).first()
    if not req:
        raise HTTPException(status_code=404, detail="Request not found")
    return req

from fastapi import FastAPI, Depends, HTTPException, Path
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from sqlalchemy import update
from typing import List
from datetime import datetime

from database import get_db, engine
import models
import schemas

# Create tables on startup (alternative to migrate)
models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Sharing Vision 2023 - Post Article API",
    description="Backend test untuk use case Post Article",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ─────────────────────────────────────────────
# 1. POST /article/ — Buat article baru
# ─────────────────────────────────────────────
@app.post("/article/", response_model=dict, status_code=201)
def create_article(payload: schemas.ArticleCreate, db: Session = Depends(get_db)):
    new_post = models.Post(
        title=payload.title,
        content=payload.content,
        category=payload.category,
        status=payload.status.value,
    )
    db.add(new_post)
    db.commit()
    db.refresh(new_post)
    return {}


# ─────────────────────────────────────────────
# 2. GET /article/<limit>/<offset> — List semua article (paging)
# ─────────────────────────────────────────────
@app.get("/article/{limit}/{offset}", response_model=List[schemas.ArticleResponse])
def get_articles(
    limit: int = Path(..., ge=1, description="Jumlah data per halaman"),
    offset: int = Path(..., ge=0, description="Mulai dari index ke-berapa"),
    db: Session = Depends(get_db),
):
    posts = db.query(models.Post).offset(offset).limit(limit).all()
    return posts


# ─────────────────────────────────────────────
# 3. GET /article/<id> — Detail article by ID
# ─────────────────────────────────────────────
@app.get("/article/{id}", response_model=schemas.ArticleResponse)
def get_article(id: int, db: Session = Depends(get_db)):
    post = db.query(models.Post).filter(models.Post.id == id).first()
    if not post:
        raise HTTPException(status_code=404, detail="Article tidak ditemukan")
    return post


# ─────────────────────────────────────────────
# 4. PUT /article/<id> — Update article by ID
# ─────────────────────────────────────────────
@app.put("/article/{id}", response_model=dict)
def update_article(id: int, payload: schemas.ArticleUpdate, db: Session = Depends(get_db)):
    post = db.query(models.Post).filter(models.Post.id == id).first()
    if not post:
        raise HTTPException(status_code=404, detail="Article tidak ditemukan")

    update_data = payload.model_dump(exclude_unset=True)
    if "status" in update_data:
        update_data["status"] = update_data["status"].value
    update_data["updated_date"] = datetime.now()

    for key, value in update_data.items():
        setattr(post, key, value)

    db.commit()
    return {}


# ─────────────────────────────────────────────
# 5. DELETE /article/<id> — Hapus article by ID
# ─────────────────────────────────────────────
@app.delete("/article/{id}", response_model=dict)
def delete_article(id: int, db: Session = Depends(get_db)):
    post = db.query(models.Post).filter(models.Post.id == id).first()
    if not post:
        raise HTTPException(status_code=404, detail="Article tidak ditemukan")
    db.delete(post)
    db.commit()
    return {}

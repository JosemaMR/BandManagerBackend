from fastapi import Depends, FastAPI
from sqlalchemy import select, text
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.band import Band, band_genres
from app.models.genre import Genre
from app.models.user import User

app = FastAPI(title="BandManager API")


@app.get("/health/db")
def health_db(db: Session = Depends(get_db)):
    db.execute(text("SELECT 1"))
    return {"conexion": "ok"}


@app.get("/health/models")
def health_models(db: Session = Depends(get_db)):
    for table in (User, Genre, Band, band_genres):
        db.execute(select(table).limit(1))
    return {"modelos": "ok"}
import csv
from pathlib import Path
from database import SessionLocal
from sqlalchemy.orm import Session
from sqlalchemy import select
from fastapi import APIRouter, Depends, HTTPException
import models

router = APIRouter()

PATH = Path(__file__).parent.parent / 'data'


class Movie():
    def __init__(self, movie_id: int, title: str, genres: str):
        self.movie_id = movie_id
        self.title = title
        self.genres = genres

class Link:
    def __init__(self, movie_id, imdbId, tmdbId) -> None:
        self.movie_id = movie_id
        self.imdbId = imdbId
        self.tmdbId = tmdbId

class Ratings:
    def __init__(self, userId, movieId, rating, timestamp) -> None:
        self.userId = userId
        self.movie_id = movieId
        self.rating = rating
        self.timestamp = timestamp

class Tags:
    def __init__(self, userId, movieId, tag, timestamp) -> None:
        self.userId = userId
        self.movieId = movieId
        self.tag = tag
        self.timestamp = timestamp


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/get_movies")
def get_movies(db: Session = Depends(get_db)):
    movies = db.scalars(select(models.Movies)).all()
    return movies

@router.get('/movies/{movie_id}')
def get_movie_id(movie_id: int, db: Session = Depends(get_db))
    movie = db.get(models.Movies, movie_id)
    if movie is None:
        raise HTTPException(status_code=404, detail="Not found")
    return movie





@router.get("/get_links")
def get_links(db: Session = Depends(get_db)):
    links = db.scalars(select(models.Links)).all()
    return links



@router.get("/get_ratings")
def get_ratings(db: Session = Depends(get_db)):
    ratings = db.scalars(select(models.Ratings)).all()

    return ratings


@router.get('/get_tags')
def get_tags(db: Session = Depends(get_db)):
    tags = db.scalars(select(models.Tags)).all()
    return tags

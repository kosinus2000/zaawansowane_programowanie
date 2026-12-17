from database import SessionLocal
from sqlalchemy.orm import Session
from sqlalchemy import select
from fastapi import APIRouter, Depends, HTTPException
import models
import schemas

router = APIRouter()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.get("/movies")
def get_movies(db: Session = Depends(get_db)):
    movies = db.scalars(select(models.Movies)).all()
    return movies


@router.get("/movies/{movie_id}")
def get_movie_id(movie_id: int, db: Session = Depends(get_db)):
    movie = db.get(models.Movies, movie_id)
    if movie is None:
        raise HTTPException(status_code=404, detail="Not found")
    return movie


@router.post("/movies", status_code=201)
def create_movie(data: schemas.MovieCreate, db: Session = Depends(get_db)):
    movie = models.Movies(**data.model_dump())
    db.add(movie)
    db.commit()
    db.refresh(movie)
    return movie


@router.put("/movies/{movie_id}")
def update_movie(movie_id: int, data: schemas.MovieUpdate,
                 db: Session = Depends(get_db)):
    movie = db.get(models.Movies, movie_id)
    if movie is None:
        raise HTTPException(status_code=404, detail="Not found")
    for field, value in data.model_dump().items():
        setattr(movie, field, value)
    db.commit()
    db.refresh(movie)
    return movie


@router.delete("/movies/{movie_id}", status_code=204)
def delete_movie(movie_id: int, db: Session = Depends(get_db)):
    movie = db.get(models.Movies, movie_id)
    if movie is None:
        raise HTTPException(status_code=404, detail="Not found")
    db.delete(movie)
    db.commit()


@router.get("/links")
def get_links(db: Session = Depends(get_db)):
    links = db.scalars(select(models.Links)).all()
    return links


@router.get("/links/{movie_id}")
def get_link_id(movie_id: int, db: Session = Depends(get_db)):
    link = db.get(models.Links, movie_id)
    if link is None:
        raise HTTPException(status_code=404, detail="Not found")
    return link


@router.post("/links", status_code=201)
def create_link(data: schemas.LinkCreate, db: Session = Depends(get_db)):
    if db.get(models.Links, data.movieId) is not None:
        raise HTTPException(status_code=409, detail="Already exists")
    link = models.Links(**data.model_dump())
    db.add(link)
    db.commit()
    db.refresh(link)
    return link


@router.put("/links/{movie_id}")
def update_link(movie_id: int, data: schemas.LinkUpdate,
                db: Session = Depends(get_db)):
    link = db.get(models.Links, movie_id)
    if link is None:
        raise HTTPException(status_code=404, detail="Not found")
    for field, value in data.model_dump().items():
        setattr(link, field, value)
    db.commit()
    db.refresh(link)
    return link


@router.delete("/links/{movie_id}", status_code=204)
def delete_link(movie_id: int, db: Session = Depends(get_db)):
    link = db.get(models.Links, movie_id)
    if link is None:
        raise HTTPException(status_code=404, detail="Not found")
    db.delete(link)
    db.commit()


@router.get("/ratings")
def get_ratings(db: Session = Depends(get_db)):
    ratings = db.scalars(select(models.Ratings)).all()
    return ratings


@router.get("/ratings/{user_id}/{movie_id}")
def get_rating_id(user_id: int, movie_id: int,
                  db: Session = Depends(get_db)):
    rating = db.get(models.Ratings, (user_id, movie_id))
    if rating is None:
        raise HTTPException(status_code=404, detail="Not found")
    return rating


@router.post("/ratings", status_code=201)
def create_rating(data: schemas.RatingCreate,
                  db: Session = Depends(get_db)):
    if db.get(models.Ratings, (data.userId, data.movieId)) is not None:
        raise HTTPException(status_code=409, detail="Already exists")
    rating = models.Ratings(**data.model_dump())
    db.add(rating)
    db.commit()
    db.refresh(rating)
    return rating


@router.put("/ratings/{user_id}/{movie_id}")
def update_rating(user_id: int, movie_id: int, data: schemas.RatingUpdate,
                  db: Session = Depends(get_db)):
    rating = db.get(models.Ratings, (user_id, movie_id))
    if rating is None:
        raise HTTPException(status_code=404, detail="Not found")
    for field, value in data.model_dump().items():
        setattr(rating, field, value)
    db.commit()
    db.refresh(rating)
    return rating


@router.delete("/ratings/{user_id}/{movie_id}", status_code=204)
def delete_rating(user_id: int, movie_id: int,
                  db: Session = Depends(get_db)):
    rating = db.get(models.Ratings, (user_id, movie_id))
    if rating is None:
        raise HTTPException(status_code=404, detail="Not found")
    db.delete(rating)
    db.commit()


@router.get("/tags")
def get_tags(db: Session = Depends(get_db)):
    tags = db.scalars(select(models.Tags)).all()
    return tags


@router.get("/tags/{tag_id}")
def get_tag_id(tag_id: int, db: Session = Depends(get_db)):
    tag = db.get(models.Tags, tag_id)
    if tag is None:
        raise HTTPException(status_code=404, detail="Not found")
    return tag


@router.post("/tags", status_code=201)
def create_tag(data: schemas.TagCreate, db: Session = Depends(get_db)):
    tag = models.Tags(**data.model_dump())
    db.add(tag)
    db.commit()
    db.refresh(tag)
    return tag


@router.put("/tags/{tag_id}")
def update_tag(tag_id: int, data: schemas.TagUpdate,
               db: Session = Depends(get_db)):
    tag = db.get(models.Tags, tag_id)
    if tag is None:
        raise HTTPException(status_code=404, detail="Not found")
    for field, value in data.model_dump().items():
        setattr(tag, field, value)
    db.commit()
    db.refresh(tag)
    return tag


@router.delete("/tags/{tag_id}", status_code=204)
def delete_tag(tag_id: int, db: Session = Depends(get_db)):
    tag = db.get(models.Tags, tag_id)
    if tag is None:
        raise HTTPException(status_code=404, detail="Not found")
    db.delete(tag)
    db.commit()

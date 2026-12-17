from pydantic import BaseModel


class MovieCreate(BaseModel):
    title: str
    genres: str


class MovieUpdate(BaseModel):
    title: str
    genres: str


class LinkCreate(BaseModel):
    movieId: int
    imdbId: int
    tmdbId: int | None = None


class LinkUpdate(BaseModel):
    imdbId: int
    tmdbId: int | None = None


class RatingCreate(BaseModel):
    userId: int
    movieId: int
    rating: float
    timestamp: int


class RatingUpdate(BaseModel):
    rating: float
    timestamp: int


class TagCreate(BaseModel):
    userId: int
    movieId: int
    tag: str
    timestamp: int


class TagUpdate(BaseModel):
    userId: int
    movieId: int
    tag: str
    timestamp: int

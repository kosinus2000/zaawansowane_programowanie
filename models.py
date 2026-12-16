from sqlalchemy.orm import Mapped, mapped_column
from database import Base

class Movies(Base):
    __tablename__ = 'movies'
    movieId : Mapped[int] = mapped_column(primary_key=True)
    title : Mapped[str] 
    genres : Mapped[str]

class Links(Base):
    __tablename__ = 'links'
    movieId: Mapped[int] = mapped_column(primary_key=True)
    imdbId : Mapped[int]
    tmdbId: Mapped[int | None]

class Ratings(Base):
    __tablename__ = 'ratings'
    userId : Mapped[int] = mapped_column(primary_key=True)
    movieId: Mapped[int] = mapped_column(primary_key=True)
    rating: Mapped[float]
    timestamp: Mapped[int]


class Tags(Base):
    __tablename__ = 'tags'
    id: Mapped[int] = mapped_column(primary_key=True)
    userId: Mapped[int]
    movieId: Mapped[int]
    tag: Mapped[str]
    timestamp: Mapped[int]

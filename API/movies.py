import csv
from pathlib import Path

from fastapi import APIRouter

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

@router.get("/get_movies")
def get_movies():
    movies = []
    with open(PATH / "movies.csv", encoding="utf-8", newline='') as f:
        reader = csv.DictReader(f)
        
        for row in reader:
            movie = Movie(movie_id=int(row['movieId']), title=row['title'], genres=row['genres'])
            movies.append(movie.__dict__)
    return movies

@router.get("/get_links")
def get_links():
    links = []
    with open(PATH / 'links.csv', encoding= 'utf-8', newline='') as f:
        reader = csv.DictReader(f)

        for row in reader:
            link = Link(movie_id=int(row['movieId']),
                        imdbId=int(row['imdbId']),
                        tmdbId=int(row['tmdbId']))
            links.append(link.__dict__)

    return links


@router.get("/get_ratings")
def get_ratings():
    ratings = []
    with open(PATH / 'ratings.csv', encoding='utf-8', newline='') as f:
        reader = csv.DictReader(f)

        for row in reader:
            rating = Ratings(userId=int(row['userId']),
                           movieId=int(row['movieId']),
                           rating=float(row['rating']),
                           timestamp=int(row['timestamp']))
            ratings.append(rating.__dict__)

    return ratings


@router.get('/get_tags')
def get_tags():
    tags = []
    with open(PATH / 'tags.csv', encoding='utf-8', newline='') as f:
        reader = csv.DictReader(f)
        for row in reader:
            tag = Tags(userId=int(row['userId']),
                       movieId=int(row['movieId']),
                       tag=row['tag'],
                       timestamp=int(row['timestamp']))
            tags.append(tag.__dict__)

    return tags

from database import Base, engine, SessionLocal
from pathlib import Path
from sqlalchemy import select, func
import csv
from models import Movies, Links, Ratings, Tags
Base.metadata.drop_all(engine)
Base.metadata.create_all(engine)


BASE_PATH = Path(__file__).parent / 'data'

def get_csv(file: str):
    items = []
    with open(BASE_PATH / file, encoding='utf-8', newline='') as f:
        reader = csv.DictReader(f)

        return list(reader)


with SessionLocal() as session:
    movies = get_csv('movies.csv')
    for ele in movies:
        movie = Movies(movieId=int(ele['movieId']),
                       title=ele['title'],
                       genres=ele['genres'])

        session.add(movie)

    session.commit()
    print(session.scalar(select(func.count()).select_from(Movies)))

with SessionLocal() as session:
    links = get_csv('links.csv')
    for ele in links:
        link = Links(movieId= int(ele['movieId']),
                     imdbId = int(ele['imdbId']),
                     tmdbId= int(ele['tmdbId']) if ele['tmdbId'] else 0)

        session.add(link)

    session.commit()
    print(session.scalar(select(func.count()).select_from(Movies)))
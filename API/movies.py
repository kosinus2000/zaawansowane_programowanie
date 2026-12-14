import csv
from pathlib import Path

from fastapi import APIRouter

router = APIRouter()

PATH = Path(__file__).parent / 'data'


class Movie():
    def __init__(self, movie_id: int, title:str, geners: str) :
        self.movie_id = movie_id
        self.title = title
        self.geners = geners


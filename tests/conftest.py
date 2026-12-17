import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

import models
from API.endpoints import get_db
from database import Base
from main import app

engine = create_engine(
    "sqlite://",
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)
TestingSessionLocal = sessionmaker(bind=engine)


@pytest.fixture
def db():
    Base.metadata.create_all(engine)
    session = TestingSessionLocal()
    yield session
    session.close()
    Base.metadata.drop_all(engine)


@pytest.fixture
def client(db):
    def override_get_db():
        yield db

    app.dependency_overrides[get_db] = override_get_db
    yield TestClient(app)
    app.dependency_overrides.clear()


@pytest.fixture
def movies(db):
    data = [
        models.Movies(movieId=1, title="Toy Story (1995)",
                      genres="Adventure|Animation|Children|Comedy|Fantasy"),
        models.Movies(movieId=2, title="Jumanji (1995)",
                      genres="Adventure|Children|Fantasy"),
        models.Movies(movieId=3, title="Grumpier Old Men (1995)",
                      genres="Comedy|Romance"),
    ]
    db.add_all(data)
    db.commit()
    return data


@pytest.fixture
def links(db):
    data = [
        models.Links(movieId=1, imdbId=114709, tmdbId=862),
        models.Links(movieId=2, imdbId=113497, tmdbId=8844),
        models.Links(movieId=791, imdbId=113610, tmdbId=None),
    ]
    db.add_all(data)
    db.commit()
    return data


@pytest.fixture
def ratings(db):
    data = [
        models.Ratings(userId=1, movieId=1, rating=4.0, timestamp=964982703),
        models.Ratings(userId=1, movieId=3, rating=4.0, timestamp=964981247),
        models.Ratings(userId=2, movieId=1, rating=3.5, timestamp=1445714994),
    ]
    db.add_all(data)
    db.commit()
    return data


@pytest.fixture
def tags(db):
    data = [
        models.Tags(userId=2, movieId=60756, tag="funny",
                    timestamp=1445714994),
        models.Tags(userId=2, movieId=60756, tag="Highly quotable",
                    timestamp=1445714996),
        models.Tags(userId=2, movieId=89774, tag="Boxing story",
                    timestamp=1445715207),
    ]
    db.add_all(data)
    db.commit()
    return data

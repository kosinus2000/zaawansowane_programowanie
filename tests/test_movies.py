from sqlalchemy import select

import models


def test_get_movies(client, movies):
    response = client.get("/movies")

    assert response.status_code == 200
    assert len(response.json()) == len(movies)
    assert response.json()[0]["title"] == "Toy Story (1995)"


def test_get_movie_id(client, movies):
    response = client.get("/movies/2")

    assert response.status_code == 200
    assert response.json()["movieId"] == 2
    assert response.json()["title"] == "Jumanji (1995)"
    assert response.json()["genres"] == "Adventure|Children|Fantasy"


def test_get_movie_id_not_found(client, movies):
    response = client.get("/movies/999")

    assert response.status_code == 404
    assert response.json() == {"detail": "Not found"}


def test_create_movie(client, db, movies):
    new_movie = {"title": "Heat (1995)", "genres": "Action|Crime|Thriller"}

    response = client.post("/movies", json=new_movie)

    assert response.status_code == 201
    assert response.json()["title"] == "Heat (1995)"
    assert response.json()["movieId"] == 4
    assert len(db.scalars(select(models.Movies)).all()) == len(movies) + 1
    assert db.get(models.Movies, 4).genres == "Action|Crime|Thriller"


def test_update_movie(client, db, movies):
    changes = {"title": "Jumanji (2017)", "genres": "Action|Adventure"}

    response = client.put("/movies/2", json=changes)

    assert response.status_code == 200
    assert response.json()["title"] == "Jumanji (2017)"
    assert db.get(models.Movies, 2).title == "Jumanji (2017)"
    assert db.get(models.Movies, 2).genres == "Action|Adventure"


def test_update_movie_not_found(client, movies):
    changes = {"title": "Test", "genres": "Drama"}

    response = client.put("/movies/999", json=changes)

    assert response.status_code == 404
    assert response.json() == {"detail": "Not found"}


def test_delete_movie(client, db, movies):
    response = client.delete("/movies/3")

    assert response.status_code == 204
    assert db.get(models.Movies, 3) is None
    assert len(db.scalars(select(models.Movies)).all()) == len(movies) - 1
    assert client.get("/movies/3").status_code == 404


def test_delete_movie_not_found(client, db, movies):
    response = client.delete("/movies/999")

    assert response.status_code == 404
    assert len(db.scalars(select(models.Movies)).all()) == len(movies)

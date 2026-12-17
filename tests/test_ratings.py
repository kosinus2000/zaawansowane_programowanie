from sqlalchemy import select

import models


def test_get_ratings(client, ratings):
    response = client.get("/ratings")

    assert response.status_code == 200
    assert len(response.json()) == len(ratings)
    assert response.json()[0]["rating"] == 4.0


def test_get_rating_id(client, ratings):
    response = client.get("/ratings/2/1")

    assert response.status_code == 200
    assert response.json()["userId"] == 2
    assert response.json()["movieId"] == 1
    assert response.json()["rating"] == 3.5


def test_get_rating_id_not_found(client, ratings):
    response = client.get("/ratings/1/999")

    assert response.status_code == 404
    assert response.json() == {"detail": "Not found"}


def test_create_rating(client, db, ratings):
    new_rating = {"userId": 3, "movieId": 2, "rating": 2.5, "timestamp": 1}

    response = client.post("/ratings", json=new_rating)

    assert response.status_code == 201
    assert response.json() == new_rating
    assert len(db.scalars(select(models.Ratings)).all()) == len(ratings) + 1
    assert db.get(models.Ratings, (3, 2)).rating == 2.5


def test_create_rating_already_exists(client, db, ratings):
    new_rating = {"userId": 1, "movieId": 1, "rating": 1.0, "timestamp": 1}

    response = client.post("/ratings", json=new_rating)

    assert response.status_code == 409
    assert len(db.scalars(select(models.Ratings)).all()) == len(ratings)


def test_update_rating(client, db, ratings):
    changes = {"rating": 1.5, "timestamp": 1700000000}

    response = client.put("/ratings/1/3", json=changes)

    assert response.status_code == 200
    assert response.json()["rating"] == 1.5
    assert db.get(models.Ratings, (1, 3)).rating == 1.5
    assert db.get(models.Ratings, (1, 3)).timestamp == 1700000000


def test_update_rating_not_found(client, ratings):
    changes = {"rating": 3.0, "timestamp": 1}

    response = client.put("/ratings/9/9", json=changes)

    assert response.status_code == 404
    assert response.json() == {"detail": "Not found"}


def test_delete_rating(client, db, ratings):
    response = client.delete("/ratings/1/3")

    assert response.status_code == 204
    assert db.get(models.Ratings, (1, 3)) is None
    assert len(db.scalars(select(models.Ratings)).all()) == len(ratings) - 1


def test_delete_rating_not_found(client, db, ratings):
    response = client.delete("/ratings/9/9")

    assert response.status_code == 404
    assert len(db.scalars(select(models.Ratings)).all()) == len(ratings)

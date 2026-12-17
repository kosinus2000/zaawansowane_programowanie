from sqlalchemy import select

import models


def test_get_tags(client, tags):
    response = client.get("/tags")

    assert response.status_code == 200
    assert len(response.json()) == len(tags)
    assert response.json()[0]["tag"] == "funny"


def test_get_tag_id(client, tags):
    response = client.get("/tags/3")

    assert response.status_code == 200
    assert response.json()["id"] == 3
    assert response.json()["tag"] == "Boxing story"
    assert response.json()["movieId"] == 89774


def test_get_tag_id_not_found(client, tags):
    response = client.get("/tags/999")

    assert response.status_code == 404
    assert response.json() == {"detail": "Not found"}


def test_create_tag(client, db, tags):
    new_tag = {"userId": 7, "movieId": 1, "tag": "pixar", "timestamp": 1}

    response = client.post("/tags", json=new_tag)

    assert response.status_code == 201
    assert response.json()["id"] == 4
    assert response.json()["tag"] == "pixar"
    assert len(db.scalars(select(models.Tags)).all()) == len(tags) + 1
    assert db.get(models.Tags, 4).tag == "pixar"


def test_update_tag(client, db, tags):
    changes = {"userId": 2, "movieId": 60756, "tag": "very funny",
               "timestamp": 1500000000}

    response = client.put("/tags/1", json=changes)

    assert response.status_code == 200
    assert response.json()["tag"] == "very funny"
    assert db.get(models.Tags, 1).tag == "very funny"
    assert db.get(models.Tags, 1).timestamp == 1500000000


def test_update_tag_not_found(client, tags):
    changes = {"userId": 1, "movieId": 1, "tag": "x", "timestamp": 1}

    response = client.put("/tags/999", json=changes)

    assert response.status_code == 404
    assert response.json() == {"detail": "Not found"}


def test_delete_tag(client, db, tags):
    response = client.delete("/tags/2")

    assert response.status_code == 204
    assert db.get(models.Tags, 2) is None
    assert len(db.scalars(select(models.Tags)).all()) == len(tags) - 1


def test_delete_tag_not_found(client, db, tags):
    response = client.delete("/tags/999")

    assert response.status_code == 404
    assert len(db.scalars(select(models.Tags)).all()) == len(tags)

from sqlalchemy import select

import models


def test_get_links(client, links):
    response = client.get("/links")

    assert response.status_code == 200
    assert len(response.json()) == len(links)
    assert response.json()[0]["imdbId"] == 114709


def test_get_link_id(client, links):
    response = client.get("/links/1")

    assert response.status_code == 200
    assert response.json()["movieId"] == 1
    assert response.json()["imdbId"] == 114709
    assert response.json()["tmdbId"] == 862


def test_get_link_id_empty_tmdb(client, links):
    response = client.get("/links/791")

    assert response.status_code == 200
    assert response.json()["tmdbId"] is None


def test_get_link_id_not_found(client, links):
    response = client.get("/links/999")

    assert response.status_code == 404
    assert response.json() == {"detail": "Not found"}


def test_create_link(client, db, links):
    new_link = {"movieId": 3, "imdbId": 113228, "tmdbId": 15602}

    response = client.post("/links", json=new_link)

    assert response.status_code == 201
    assert response.json() == new_link
    assert len(db.scalars(select(models.Links)).all()) == len(links) + 1
    assert db.get(models.Links, 3).imdbId == 113228


def test_create_link_already_exists(client, db, links):
    new_link = {"movieId": 1, "imdbId": 1, "tmdbId": 1}

    response = client.post("/links", json=new_link)

    assert response.status_code == 409
    assert len(db.scalars(select(models.Links)).all()) == len(links)


def test_update_link(client, db, links):
    changes = {"imdbId": 999999, "tmdbId": 123}

    response = client.put("/links/2", json=changes)

    assert response.status_code == 200
    assert response.json()["imdbId"] == 999999
    assert db.get(models.Links, 2).imdbId == 999999
    assert db.get(models.Links, 2).tmdbId == 123


def test_update_link_not_found(client, links):
    response = client.put("/links/999", json={"imdbId": 1, "tmdbId": 1})

    assert response.status_code == 404
    assert response.json() == {"detail": "Not found"}


def test_delete_link(client, db, links):
    response = client.delete("/links/2")

    assert response.status_code == 204
    assert db.get(models.Links, 2) is None
    assert len(db.scalars(select(models.Links)).all()) == len(links) - 1


def test_delete_link_not_found(client, db, links):
    response = client.delete("/links/999")

    assert response.status_code == 404
    assert len(db.scalars(select(models.Links)).all()) == len(links)

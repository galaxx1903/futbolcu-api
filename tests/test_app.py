import pytest

from app import create_app


@pytest.fixture
def app(tmp_path):
    return create_app(tmp_path / "test.db")


@pytest.fixture
def client(app):
    return app.test_client()


def test_T1_empty_player_list_returns_200_and_empty_array(client):
    response = client.get("/api/futbolcular")

    assert response.status_code == 200
    assert response.get_json() == []


def test_T2_valid_post_returns_201_with_id_and_player_data(client):
    response = client.post(
        "/api/futbolcular",
        json={"ad": "Ada Yilmaz", "takim": "Anadolu FK", "forma_no": 8},
    )

    assert response.status_code == 201
    player = response.get_json()
    assert player["id"]
    assert player["ad"] == "Ada Yilmaz"
    assert player["takim"] == "Anadolu FK"
    assert player["forma_no"] == 8


def test_T3_post_without_name_returns_400_json_error(client):
    response = client.post("/api/futbolcular", json={"takim": "Anadolu FK"})

    assert response.status_code == 400
    assert response.is_json
    assert response.get_json()["hata"]


def test_T4_get_missing_player_returns_404(client):
    response = client.get("/api/futbolcular/9999")

    assert response.status_code == 404


def test_T5_put_changes_team_and_get_confirms_it(client):
    created = client.post(
        "/api/futbolcular",
        json={"ad": "Ada Yilmaz", "takim": "Eski Takim"},
    ).get_json()

    updated = client.put(
        "/api/futbolcular/{}".format(created["id"]),
        json={"ad": "Ada Yilmaz", "takim": "Yeni Takim"},
    )
    fetched = client.get("/api/futbolcular/{}".format(created["id"]))

    assert updated.status_code == 200
    assert updated.get_json()["takim"] == "Yeni Takim"
    assert fetched.status_code == 200
    assert fetched.get_json()["takim"] == "Yeni Takim"


def test_T6_delete_returns_204_and_deleted_player_returns_404(client):
    created = client.post(
        "/api/futbolcular",
        json={"ad": "Ada Yilmaz", "takim": "Anadolu FK"},
    ).get_json()

    deleted = client.delete("/api/futbolcular/{}".format(created["id"]))
    fetched = client.get("/api/futbolcular/{}".format(created["id"]))

    assert deleted.status_code == 204
    assert fetched.status_code == 404


def test_T7_search_is_case_insensitive_and_returns_only_matches(client):
    client.post(
        "/api/futbolcular",
        json={"ad": "Lionel Messi", "takim": "Inter Miami"},
    )
    client.post(
        "/api/futbolcular",
        json={"ad": "Cristiano Ronaldo", "takim": "Al Nassr"},
    )

    response = client.get("/api/futbolcular?q=mEsSi")

    assert response.status_code == 200
    assert [player["ad"] for player in response.get_json()] == ["Lionel Messi"]


def test_T8_recreating_app_with_same_database_preserves_players(tmp_path):
    database_path = tmp_path / "persistent.db"
    first_client = create_app(database_path).test_client()
    created = first_client.post(
        "/api/futbolcular",
        json={"ad": "Ada Yilmaz", "takim": "Anadolu FK", "forma_no": 8},
    ).get_json()

    second_client = create_app(database_path).test_client()
    response = second_client.get("/api/futbolcular/{}".format(created["id"]))

    assert response.status_code == 200
    assert response.get_json()["ad"] == "Ada Yilmaz"
    assert response.get_json()["takim"] == "Anadolu FK"
    assert response.get_json()["forma_no"] == 8


def test_T9_malformed_json_post_returns_400(client):
    response = client.post(
        "/api/futbolcular",
        data="{",
        content_type="application/json",
    )

    assert response.status_code == 400
    assert response.is_json
    assert response.get_json()["hata"]


def test_T10_root_returns_api_name_and_endpoint_list(client):
    response = client.get("/")

    assert response.status_code == 200
    data = response.get_json()
    assert data["api"] == "Futbolcu API"
    assert data["endpointler"] == [
        "GET /api/futbolcular",
        "GET /api/futbolcular/<id>",
        "POST /api/futbolcular",
        "PUT /api/futbolcular/<id>",
        "DELETE /api/futbolcular/<id>",
    ]

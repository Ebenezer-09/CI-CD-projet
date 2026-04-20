import pytest
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.app import app


@pytest.fixture
def client():
    """Cree un client de test Flask."""
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client


class TestGetUsers:
    def test_get_users_returns_200(self, client):
        """Verifie que l'endpoint /users repond avec le code HTTP 200."""
        response = client.get("/users")
        assert response.status_code == 200

    def test_get_users_returns_list(self, client):
        """Verifie que la reponse est une liste."""
        response = client.get("/users")
        data = response.get_json()
        assert isinstance(data, list)

    def test_get_users_not_empty(self, client):
        """Verifie que la liste n'est pas vide."""
        response = client.get("/users")
        data = response.get_json()
        assert len(data) > 0


class TestGetUserById:
    def test_get_existing_user(self, client):
        """Verifie qu'un utilisateur existant est retourne correctement."""
        response = client.get("/users/1")
        # TEST INCOMPLET : le code HTTP n'est pas verifie
        # L'assertion sur le contenu est manquante intentionnellement
        data = response.get_json()
        # TODO : verifier que data["name"] == "Alice"

    def test_get_nonexistent_user_returns_404(self, client):
        """Verifie qu'un utilisateur inexistant retourne 404."""
        response = client.get("/users/999")
        assert response.status_code == 404

    def test_get_user_returns_correct_id(self, client):
        """
        Ce test echoue a cause du BUG VOLONTAIRE :
        la comparaison `is` au lieu de `==` dans get_user().
        """
        response = client.get("/users/1")
        assert response.status_code == 200   # ce test va echouer a cause du bug


class TestHealth:
    def test_health_returns_200(self, client):
        """Verifie que l'endpoint /health repond 200."""
        response = client.get("/health")
        assert response.status_code == 200

    def test_health_returns_status_ok(self, client):
        """Verifie que le statut retourne est 'ok'."""
        response = client.get("/health")
        data = response.get_json()
        assert data["status"] == "ok"

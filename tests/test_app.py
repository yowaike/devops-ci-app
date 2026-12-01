"""Модульные тесты HTTP-интерфейса."""
# pylint: disable=redefined-outer-name
import pytest

from app import create_app


@pytest.fixture()
def test_client():
    """Создаёт изолированный тестовый клиент Flask."""
    app = create_app()
    app.config.update(TESTING=True)
    with app.test_client() as test_client:
        yield test_client


def test_health(test_client):
    """Проверяет код и тело ответа health endpoint."""
    response = test_client.get("/health")
    assert response.status_code == 200
    assert response.get_json() == {"status": "ok"}


def test_index(test_client):
    """Проверяет основные сведения о службе."""
    response = test_client.get("/")
    assert response.status_code == 200
    assert response.get_json() == {
        "service": "devops-ci-app",
        "version": "1.1.0-kazakova",
        "status": "running",
    }

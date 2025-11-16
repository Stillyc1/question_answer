import pytest
from httpx import AsyncClient


@pytest.mark.asyncio
async def test_create_question(client: AsyncClient):
    response = await client.post(
        "/questions/",
        json={
            "text": "Какой сегодня день?",
            "theme_id": 1
        }
    )
    assert response.status_code == 201
    data = response.json()
    assert data["text"] == "Какой сегодня день?"
    assert data["id"] == 1


@pytest.mark.asyncio
async def test_get_questions(client: AsyncClient):
    await client.post("/questions/", json={"text": "Что нового?", "theme_id": 1})

    response = await client.get("/questions/")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 2


@pytest.mark.asyncio
async def test_get_question_by_id(client: AsyncClient):
    response = await client.get("/questions/1/")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == 1
    assert "answers" in data


@pytest.mark.asyncio
async def test_get_question_by_id_not_found(client: AsyncClient):
    response = await client.get("/questions/999/")
    assert response.status_code == 404
    assert response.json()["detail"] == "Вопрос не найден."


@pytest.mark.asyncio
async def test_delete_question(client: AsyncClient):
    response = await client.delete("/questions/1/")
    assert response.status_code == 200
    assert response.json() is True

    # Проверим, что удалён
    get_response = await client.get("/questions/1/")
    assert get_response.status_code == 404


@pytest.mark.asyncio
async def test_delete_question_not_found(client: AsyncClient):
    response = await client.delete("/questions/999/")
    assert response.status_code == 404
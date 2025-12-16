import pytest


@pytest.mark.asyncio
async def test_create_and_redirect_flow(client):
    # 1. Create Link
    response = await client.post("/api/v1/links", json={"original_url": "https://example.com"})
    assert response.status_code == 201
    data = response.json()
    assert "code" in data
    assert data["original_url"] == "https://example.com/"
    code = data["code"]
    
    # 2. Redirect
    response = await client.get(f"/{code}", follow_redirects=False)
    assert response.status_code == 307
    assert response.headers["location"] == "https://example.com/"

@pytest.mark.asyncio
async def test_redirect_not_found(client):
    response = await client.get("/nonexistent")
    assert response.status_code == 404

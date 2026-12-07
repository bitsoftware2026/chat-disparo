import pytest
from httpx import AsyncClient, ASGITransport
import uuid
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker

from backend.main import app
from backend.database import get_db, Base
from backend.models import Lead, LeadStatusEnum

# Use a purely in-memory SQLite database for testing async
TEST_DATABASE_URL = "sqlite+aiosqlite:///:memory:"
engine_test = create_async_engine(TEST_DATABASE_URL, echo=False)
TestingSessionLocal = sessionmaker(
    bind=engine_test,
    class_=AsyncSession,
    expire_on_commit=False,
)

async def override_get_db():
    async with TestingSessionLocal() as session:
        yield session

app.dependency_overrides[get_db] = override_get_db

import pytest_asyncio

@pytest_asyncio.fixture(autouse=True)
async def setup_db():
    async with engine_test.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield
    async with engine_test.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)

@pytest.mark.asyncio
async def test_health_check():
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as ac:
        response = await ac.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"

@pytest.mark.asyncio
async def test_search_prospects():
    # Arrange
    payload = {
        "query": "Restaurante",
        "location": "Sao Paulo",
        "radius_km": 5
    }
    
    # Act
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as ac:
        response = await ac.post("/api/v1/prospects/search", json=payload, headers={"X-Canvas-Fingerprint": "mocked_hash"})
        
    # Assert
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) == 2
    assert "Restaurante" in data[0]["name"]
    assert data[0]["status"] == "DISCOVERED"

@pytest.mark.asyncio
async def test_enrich_prospect():
    # Arrange - create lead manually
    async with TestingSessionLocal() as session:
        lead = Lead(name="Test Lead", google_place_id="123")
        session.add(lead)
        await session.commit()
        await session.refresh(lead)
        lead_id = lead.id

    # Act
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as ac:
        response = await ac.post(f"/api/v1/prospects/{lead_id}/enrich", headers={"X-Canvas-Fingerprint": "mock_hash"})
        
    # Assert
    assert response.status_code == 200
    data = response.json()
    assert data["company_legal_name"] == "Test Lead LTDA"
    assert data["has_ssl"] is False
    assert "seo_score" in data

@pytest.mark.asyncio
async def test_whatsapp_outreach():
    # Arrange
    async with TestingSessionLocal() as session:
        lead = Lead(name="Outreach Lead")
        session.add(lead)
        await session.commit()
        await session.refresh(lead)
        lead_id = str(lead.id)

    payload = {
        "lead_id": lead_id,
        "channel": "WHATSAPP",
        "template_id": "test_template",
        "personalized_message": "Hello"
    }

    # Act
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as ac:
        response = await ac.post("/api/v1/outreach/whatsapp", json=payload, headers={"X-Canvas-Fingerprint": "hash"})

    # Assert
    assert response.status_code == 200
    data = response.json()
    assert data["lead_id"] == lead_id
    assert data["status"] == "SENT"
    assert data["message_content"] == "Hello"

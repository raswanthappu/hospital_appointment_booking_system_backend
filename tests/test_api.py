import pytest
from datetime import datetime, timedelta
from beanie import PydanticObjectId, Document
from httpx import AsyncClient, ASGITransport
from app.main import app
from app.models.documents import Doctor, Appointment, User
import app.api.doctors as doctors_module


# -----------------------------
#  GLOBAL FIXTURES
# -----------------------------

@pytest.fixture(autouse=True)
def disable_beanie(monkeypatch):
    """Mock Beanie internals to avoid MongoDB dependency."""
    class DummyCollection:
        pymongo_collection = None

    dummy = DummyCollection()

    def fake_collection(*a, **kw):
        return dummy

    for attr in [
        "_get_collection",
        "get_motor_collection",
        "get_collection",
        "get_collection_name",
        "get_settings",
        "init_collection",
    ]:
        monkeypatch.setattr(Document, attr, classmethod(lambda *a, **kw: fake_collection()), raising=False)

    monkeypatch.setattr(Document, "__beanie_collection__", dummy, raising=False)
    monkeypatch.setattr(Document, "_is_initialized", True, raising=False)


@pytest.fixture(autouse=True)
async def override_dependencies():
    """Bypass real authentication dependencies for all routes."""
    async def mock_admin_user():
        return User(
            id=PydanticObjectId(),
            username="admin",
            hashed_password="hash",
            role="admin",
        )

    async def mock_normal_user():
        return User(
            id=PydanticObjectId(),
            username="raswanth",
            hashed_password="hash",
            role="user",
        )

    app.dependency_overrides[doctors_module.require_admin] = mock_admin_user
    app.dependency_overrides[doctors_module.get_current_user_from_token] = mock_normal_user


def make_client():
    """Create AsyncClient compatible with HTTPX >= 0.28."""
    transport = ASGITransport(app=app)
    return AsyncClient(transport=transport, base_url="http://test")


# -----------------------------
#  TEST CASES
# -----------------------------

@pytest.mark.asyncio
async def test_generate_time_slots():
    """✅ Time slot generation logic."""
    from app.api.doctors import generate_time_slots, VALID_START_TIME, VALID_END_TIME
    slots = generate_time_slots(8)
    assert len(slots) == 8
    assert slots[0] == VALID_START_TIME.strftime("%H:%M")
    assert slots[-1] <= VALID_END_TIME.strftime("%H:%M")



@pytest.mark.asyncio
async def test_get_available_doctors(monkeypatch):
    """✅ Should return available doctors."""
    doc = Doctor(
        id=PydanticObjectId(),
        name="Dr. John",
        specialty="ENT",
        slots_per_day=8,
        available_days=["Monday", "Tuesday"],
        available_slots=8,
    )

    class DummyDoctors:
        async def to_list(self): return [doc]

    class DummyAppointments:
        async def to_list(self): return []

    def mock_find_all(*a, **kw): return DummyDoctors()
    def mock_find_appointments(*a, **kw): return DummyAppointments()

    monkeypatch.setattr(Doctor, "find_all", staticmethod(mock_find_all))
    monkeypatch.setattr(Appointment, "find", staticmethod(mock_find_appointments))

    client = make_client()
    response = await client.get("/doctors/available?day=Monday")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert "available_slots" in data[0]
    assert "name" in data[0]


@pytest.mark.asyncio
async def test_get_doctor_details_not_found(monkeypatch):
    """❌ Invalid doctor ID should return 404."""
    async def mock_get_none(*a, **kw): return None
    monkeypatch.setattr(Doctor, "get", staticmethod(mock_get_none))

    client = make_client()
    invalid_id = str(PydanticObjectId())
    response = await client.get(f"/doctors/{invalid_id}")
    assert response.status_code == 404


@pytest.mark.asyncio
async def test_get_doctor_details_success(monkeypatch):
    """✅ Valid doctor details returned."""
    doc = Doctor(
        id=PydanticObjectId(),
        name="Dr. Raj",
        specialty="Pediatrics",
        slots_per_day=6,
        available_days=["Monday"],
        available_slots=6,
    )

    async def mock_get(id): return doc
    monkeypatch.setattr(Doctor, "get", staticmethod(mock_get))

    client = make_client()
    response = await client.get(f"/doctors/{doc.id}")
    assert response.status_code == 200
    assert response.json()["name"] == "Dr. Raj"

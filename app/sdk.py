import requests
from healthcare_sdk.openapi_client import Configuration, ApiClient
from healthcare_sdk.openapi_client.api.doctors_api import DoctorsApi
from healthcare_sdk.openapi_client.models.doctor_create import DoctorCreate

# ======================
# 1️⃣ Login to get token
# ======================
LOGIN_URL = "http://localhost:8000/login"  # ✅ Correct endpoint from your FastAPI app

login_data = {
    "username": "raswanthappu",
    "password": "230923"
}

resp = requests.post(LOGIN_URL, json=login_data)
if resp.status_code != 200:
    raise Exception(f"❌ Login failed: {resp.text}")

token = resp.json()["access_token"]
print("🔑 Got token:", token[:25] + "...")

# ======================
# 2️⃣ Configure SDK client with token
# ======================
cfg = Configuration(host="http://localhost:8000")
cfg.access_token = token  # ✅ This adds the Bearer token automatically

client = ApiClient(configuration=cfg)
doctors_api = DoctorsApi(api_client=client)

# ======================
# 3️⃣ Add a doctor (authorized route)
# ======================
new_doc = DoctorCreate(
    name="Dr. Sarah Connor",
    specialty="Neurology",
    slots_per_day=8,
    available_days=["Monday", "Wednesday"]
)

try:
    created = doctors_api.add_doctor_doctors_post(doctor_create=new_doc.to_dict())
    print("✅ Created Doctor:", created)
except Exception as e:
    print("❌ Failed to create doctor:", e)

# ======================
# 4️⃣ List all doctors
# ======================
try:
    all_docs = doctors_api.list_doctors_doctors_get()
    print("📋 All Doctors:", all_docs)
except Exception as e:
    print("❌ Failed to list doctors:", e)


````markdown
# 🏥 Healthcare Booking System - Backend (FastAPI + Beanie)

This is the **backend service** for the Healthcare Booking System, built with **FastAPI**, **Beanie (MongoDB ODM)**, and **JWT authentication**.  
It powers doctor management, patient appointment scheduling, and slot analytics.

---

## 🚀 Features

- 👨‍⚕️ Doctor CRUD operations (add, list, update, delete)  
- 📅 Appointment booking and cancellation  
- ⏰ Real-time available slot calculation  
- 🔒 JWT-based authentication (Admin / User roles)  
- 🧪 Pytest-based automated testing  
- 📊 Modular, scalable API design  

---

## 🧰 Tech Stack

| Component | Technology |
|------------|-------------|
| Backend Framework | FastAPI |
| Database ODM | Beanie (MongoDB) |
| Database | MongoDB |
| Authentication | JWT Tokens |
| Testing | Pytest + FastAPI TestClient |

---

## ⚙️ Setup & Installation

### 1️⃣ Create and activate a virtual environment

```bash
python -m venv venv
# On Windows
venv\Scripts\activate
# On Linux/Mac
source venv/bin/activate
````

### 2️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

### 3️⃣ Configure environment

Create a `.env` file inside `backend/`:

```env
MONGO_URI=mongodb://localhost:27017/healthcare
JWT_SECRET=supersecretkey
```

### 4️⃣ Run the backend

```bash
uvicorn app.main:app --reload
```

Then open 👉 [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

---

## 🧪 Run Tests

To execute all tests (mocked, DB-free):

```bash
pytest -v
```

All tests should pass ✅

---

## 📚 API Endpoints

| Method | Endpoint                     | Description                        |
| ------ | ---------------------------- | ---------------------------------- |
| GET    | `/doctors/available`         | Get available doctors & time slots |
| POST   | `/doctors/`                  | Add a new doctor *(admin only)*    |
| GET    | `/doctors/{id}/booked_slots` | Get booked slots for a doctor      |
| DELETE | `/doctors/appointments/{id}` | Cancel an appointment *(user)*     |
| POST   | `/auth/login`                | Authenticate user/admin            |


## 🏁 Author

**Raswanth A**
*Healthcare Booking System © 2025*

```



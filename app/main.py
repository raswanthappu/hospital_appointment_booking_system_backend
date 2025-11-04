from fastapi import FastAPI, status, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from typing import Dict, Any

from db import init_db
from api import doctors
from auth import login_for_access_token, register_new_user 
from models.documents import LoginRequest, UserCreate

@asynccontextmanager
async def lifespan(app: FastAPI):
    await init_db()
    yield

app = FastAPI(
    title="Healthcare Appointment Booking System",
    description="FastAPI Backend for managing doctor availability and patient appointments, with role-based access.",
    version="1.0.0",
    lifespan=lifespan
)

origins = ["http://localhost", "http://localhost:3000"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/login", response_model=Dict[str, str], tags=["auth"])
async def login(credentials: LoginRequest):
    return await login_for_access_token(credentials)

@app.post("/signup", response_model=Dict[str, str], status_code=status.HTTP_201_CREATED, tags=["auth"])
async def signup(user_data: UserCreate):
    return await register_new_user(user_data)

app.include_router(doctors.router)

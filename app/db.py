import os
from motor.motor_asyncio import AsyncIOMotorClient
from beanie import init_beanie
from models.documents import Doctor, Appointment, User
from dotenv import load_dotenv
from auth import get_password_hash

load_dotenv()

MONGO_URL = os.environ.get("MONGO_URL", "mongodb://localhost:27017")
DB_NAME = os.environ.get("MONGO_DB", "healthcare_db")


async def seed_users():
    """Seeds the database with initial Admin and Normal User accounts."""
    
    # 1. Admin User
    if not await User.find_one(User.username == "admin"):
        admin_user = User(
            username="admin",
            hashed_password=get_password_hash("adminpassword"), # Password: adminpassword
            role="admin"
        )
        await admin_user.insert()
        print("Seeded Admin user: 'admin' (Password: adminpassword)")

    # 2. Normal User
    if not await User.find_one(User.username == "user"):
        normal_user = User(
            username="user",
            hashed_password=get_password_hash("userpassword"), # Password: userpassword
            role="user"
        )
        await normal_user.insert()
        print("Seeded Normal user: 'user' (Password: userpassword)")


async def init_db():
    """Initializes the MongoDB connection and seeds initial data."""
    try:
        # Create Motor client
        client = AsyncIOMotorClient(MONGO_URL)

        # Extract the database name from the URI
        db_name = client.get_default_database().name

        # Initialize Beanie with all document models
        await init_beanie(
            database=client[db_name],
            document_models=[
                Doctor,
                Appointment,
                User, # Include the new User model
            ]
        )
        print("Database connection successful and Beanie initialized.")
        
        # Seed initial users
        await seed_users()
        
    except Exception as e:
        print(f"Error initializing database: {e}")
        pass
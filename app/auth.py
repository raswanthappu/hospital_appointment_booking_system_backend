import os
from datetime import datetime, timedelta, timezone
from typing import Annotated, Dict, Any

from fastapi import Header, HTTPException, status, Depends
from passlib.context import CryptContext
from jose import jwt, JWTError

# Updated imports
from models.documents import User, LoginRequest, UserCreate 

# --- SECURITY CONSTANTS ---
SECRET_KEY = os.getenv("SECRET_KEY", "THIS_IS_A_DEV_SECRET_SHOULD_BE_LONG_AND_RANDOM")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60

# --- PASSWORD HASHING ---
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Verifies a plain password against a hashed one."""
    return pwd_context.verify(plain_password, hashed_password)

def get_password_hash(password: str) -> str:
    """Hashes a password."""
    return pwd_context.hash(password)

# --- JWT FUNCTIONS ---
def create_access_token(data: Dict[str, Any], expires_delta: timedelta | None = None) -> str:
    """Creates a JSON Web Token (JWT)."""
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.now(timezone.utc) + expires_delta
    else:
        expire = datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt

# --- AUTH HANDLERS (Login & Register) ---

async def authenticate_user(username: str, password: str) -> User | None:
    """Checks credentials against the MongoDB User collection."""
    user = await User.find_one(User.username == username)
    if not user:
        return None
    if not verify_password(password, user.hashed_password):
        return None
    return user

async def login_for_access_token(credentials: LoginRequest) -> Dict[str, str]:
    """Authenticates the user and returns a token."""
    user = await authenticate_user(credentials.username, credentials.password)
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user.username, "role": user.role}, expires_delta=access_token_expires
    )
    return {"access_token": access_token, "token_type": "Bearer", "role": user.role}

async def register_new_user(user_data: UserCreate) -> Dict[str, str]:
    """Registers a new user account in the database."""
    
    # 1. Check if username already exists
    existing_user = await User.find_one(User.username == user_data.username)
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Username already registered."
        )

    # 2. Hash password and enforce 'user' role for self-registration
    hashed_password = get_password_hash(user_data.password)
    
    new_user = User(
        username=user_data.username,
        hashed_password=hashed_password,
        role="user" # Enforce 'user' role
    )

    # 3. Save to MongoDB
    await new_user.insert()

    return {"message": f"User {new_user.username} successfully registered."}


# --- FASTAPI DEPENDENCIES (remain the same) ---

async def get_current_user_from_token(authorization: Annotated[str | None, Header()] = None) -> User:
    """Dependency that extracts user from JWT in the Authorization header."""
    
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not authenticated. Must provide a Bearer token.",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    token = authorization.split(" ")[1]
    
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username: str = payload.get("sub")
        role: str = payload.get("role")
        if username is None or role is None:
            raise JWTError
    except JWTError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid authentication credentials or token expired.",
            headers={"WWW-Authenticate": "Bearer"},
        )
        
    user = await User.find_one(User.username == username)
    if user is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found.")
        
    return user

async def require_admin(current_user: Annotated[User, Depends(get_current_user_from_token)]):
    """Dependency that requires the current user to be an 'admin'."""
    if current_user.role != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Insufficient permissions. Admin access required."
        )
    return current_user
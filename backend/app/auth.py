from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from jose import jwt
from datetime import datetime, timedelta
from pydantic import BaseModel
from sqlalchemy.orm import Session
from . import models, schemas, database
import random
import string
from typing import Optional, List

router = APIRouter(prefix="/api/user", tags=["Authantication& User Management"])
http_bearer = HTTPBearer()

def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(http_bearer), db: Session = Depends(get_db)):
    try:
        payload = jwt.decode(credentials.credentials, SECRET_KEY, algorithms=[ALGORITHM])
        email = payload.get("sub")
        user = db.query(models.User).filter(models.User.email == email).first()
        if not user:
            raise HTTPException(status_code=401, detail="Invalid token user")
        return user
    except Exception:
        raise HTTPException(status_code=401, detail="Invalid token")

def check_manager_role(user: models.User = Depends(get_current_user)):
    if user.role != "manager":
        raise HTTPException(status_code=403, detail="Manager access required")
    return user



SECRET_KEY = "your-secret-key"  # Change this in production
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60

def fake_hash_password(password: str):
    return password + "notreallyhashed"

def create_access_token(data: dict, expires_delta: timedelta = None):
    to_encode = data.copy()
    expire = datetime.utcnow() + (expires_delta or timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES))
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt

class LoginRequest(BaseModel):
    email: str
    password: str

def authenticate_user(db: Session, email: str, password: str) -> Optional[models.User]:
    user = db.query(models.User).filter(models.User.email == email).first()
    if user and user.hashed_password == fake_hash_password(password):
        return user
    return None

@router.post("/create-first-manager")
def create_manager(db: Session = Depends(get_db)):
    user = models.User(
        email="admin@gmail.com",
        full_name="Admin",
        employee_id="EMP001",
        role="manager",
        hashed_password=fake_hash_password("admin123"),
        is_active=True
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return {"message": "Manager created successfully"}

@router.post("/login")
def login(login_req: LoginRequest, db: Session = Depends(get_db)):
    user = authenticate_user(db, login_req.email, login_req.password)
    if not user:
        raise HTTPException(status_code=400, detail="Incorrect email or password")
    access_token = create_access_token({"sub": user.email})
    return {"access_token": access_token, "token_type": "bearer"}

@router.post("/register", response_model=schemas.UserOut)
def register(
    credentials: HTTPAuthorizationCredentials = Depends(http_bearer),
    user: schemas.UserRegister = None,
    db: Session = Depends(get_db)
):
    # Decode JWT and check manager role
    try:
        payload = jwt.decode(credentials.credentials, SECRET_KEY, algorithms=[ALGORITHM])
        email = payload.get("sub")
        manager = db.query(models.User).filter(models.User.email == email).first()
        if not manager or manager.role != "manager":
            raise HTTPException(status_code=403, detail="Manager access required")
    except Exception:
        raise HTTPException(status_code=401, detail="Invalid token")
    db_user = db.query(models.User).filter(models.User.email == user.email).first()
    if db_user:
        raise HTTPException(status_code=400, detail="Email already registered")
    # Generate 8-char password
    password = ''.join(random.choices(string.ascii_letters + string.digits, k=8))
    # In production, send password to user.email
    print(f"[DEBUG] Send password '{password}' to {user.email}")
    new_user = models.User(
        email=user.email,
        full_name=user.name,
        employee_id=user.employee_id,
        role=user.role,
        hashed_password=fake_hash_password(password),
        is_active=True
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

@router.get("/me", response_model=schemas.UserOut)
def me(
    credentials: HTTPAuthorizationCredentials = Depends(http_bearer),
    db: Session = Depends(get_db)
):
    try:
        payload = jwt.decode(credentials.credentials, SECRET_KEY, algorithms=[ALGORITHM])
        email = payload.get("sub")

        user = db.query(models.User).filter(models.User.email == email).first()

        if not user:
            raise HTTPException(status_code=401, detail="Invalid authentication")

        return user

    except Exception:
        raise HTTPException(status_code=401, detail="Invalid token")

@router.post("/logout")
def logout(credentials: HTTPAuthorizationCredentials = Depends(http_bearer)):
    # In production, handle token blacklist or client-side token removal
    return {"message": "Logged out"}


from fastapi import Query

@router.post("/read", response_model=List[schemas.UserOut])
def read_users(
    credentials: HTTPAuthorizationCredentials = Depends(http_bearer),
    db: Session = Depends(get_db),
    user_id: Optional[int] = Query(None, description="User ID to filter by")
):
    try:
        payload = jwt.decode(credentials.credentials, SECRET_KEY, algorithms=[ALGORITHM])
        email = payload.get("sub")
        current_user = db.query(models.User).filter(models.User.email == email).first()
        if not current_user:
            raise HTTPException(status_code=401, detail="Invalid token user")
    except Exception:
        raise HTTPException(status_code=401, detail="Invalid token")

    if current_user.role == "manager":
        if user_id is not None:
            user = db.query(models.User).filter(models.User.id == user_id).first()
            if not user:
                raise HTTPException(status_code=404, detail="User not found")
            return [user]
        return db.query(models.User).all()
    else:  # worker
        return [current_user]


@router.post("/update/{id}", response_model=schemas.UserOut)
def update_user(
    id: int,
    credentials: HTTPAuthorizationCredentials = Depends(http_bearer),
    update_req: schemas.UserUpdateRequest = None,
    db: Session = Depends(get_db)
):
    try:
        payload = jwt.decode(credentials.credentials, SECRET_KEY, algorithms=[ALGORITHM])
        email = payload.get("sub")
        current_user = db.query(models.User).filter(models.User.email == email).first()
        if not current_user:
            raise HTTPException(status_code=401, detail="Invalid token user")
    except Exception:
        raise HTTPException(status_code=401, detail="Invalid token")

    user = db.query(models.User).filter(models.User.id == id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    # Manager can update any user, worker can only update self (not role/is_active)
    if current_user.role == "manager":
        if update_req.name is not None:
            user.full_name = update_req.name
        if update_req.email is not None:
            user.email = update_req.email
        if update_req.role is not None:
            user.role = update_req.role
        if update_req.is_active is not None:
            user.is_active = bool(update_req.is_active)
    else:
        if user.id != current_user.id:
            raise HTTPException(status_code=403, detail="Workers can only update their own profile")
        if update_req.name is not None:
            user.full_name = update_req.name
        if update_req.email is not None:
            user.email = update_req.email
        # Workers cannot update role or is_active
        if update_req.role is not None or update_req.is_active is not None:
            raise HTTPException(status_code=403, detail="Workers cannot update role or is_active")
    db.commit()
    db.refresh(user)
    return user


@router.post("/change-password", response_model=str)
def change_password(
    credentials: HTTPAuthorizationCredentials = Depends(http_bearer),
    req: schemas.ChangePasswordRequest = None,
    db: Session = Depends(get_db)
):
    try:
        payload = jwt.decode(credentials.credentials, SECRET_KEY, algorithms=[ALGORITHM])
        email = payload.get("sub")
        user = db.query(models.User).filter(models.User.email == email).first()
        if not user:
            raise HTTPException(status_code=401, detail="Invalid token user")
    except Exception:
        raise HTTPException(status_code=401, detail="Invalid token")
    if not req or not req.current_password or not req.new_password:
        raise HTTPException(status_code=422, detail="current_password and new_password required")
    if user.hashed_password != fake_hash_password(req.current_password):
        raise HTTPException(status_code=400, detail="Incorrect current password")
    user.hashed_password = fake_hash_password(req.new_password)
    db.commit()
    return "Password changed successfully"


class ForgotPasswordRequest(BaseModel):
    email: str

@router.post("/forgot-password", response_model=str)
def forgot_password(req: ForgotPasswordRequest, db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.email == req.email).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    # Generate new 8-char password
    new_password = ''.join(random.choices(string.ascii_letters + string.digits, k=8))
    user.hashed_password = fake_hash_password(new_password)
    db.commit()
    # In production, send new_password to user.email
    print(f"[DEBUG] Send new password '{new_password}' to {req.email}")
    return "Password reset instructions sent to email"

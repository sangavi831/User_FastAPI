from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database.session import SessionLocal
from app.schemas.user_schema import UserCreate, UserLogin, UserResponse
from app.services.user_service import register_user, login_user, list_users
from app.exceptions.user_exceptions import UserAlreadyExistsException, InvalidCredentialsException


router = APIRouter(prefix="/users", tags=["Users"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/register", response_model=UserResponse)
def register(user: UserCreate, db: Session = Depends(get_db)):
    try:
        return register_user(db, user.name, user.email, user.password)
    except UserAlreadyExistsException:
        raise HTTPException(status_code=400, detail="User already exists")


@router.post("/login")
def login(user: UserLogin, db: Session = Depends(get_db)):
    try:
        return login_user(db, user.email, user.password)
    except InvalidCredentialsException:
        raise HTTPException(status_code=401, detail="Invalid credentials")


@router.get("/", response_model=list[UserResponse])
def get_users(db: Session = Depends(get_db)):
    return list_users(db)

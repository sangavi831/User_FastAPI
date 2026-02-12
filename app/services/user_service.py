from sqlalchemy.orm import Session
from app.repositories.user_repository import  get_user_by_email,create_user,get_all_users

from app.models.user import User
from app.core.security import hash_password, verify_password
from app.exceptions.user_exceptions import UserAlreadyExistsException,InvalidCredentialsException


def register_user(db: Session, name: str, email: str, password: str):
    if get_user_by_email(db, email):
        raise UserAlreadyExistsException()

    hashed_pw = hash_password(password)

    new_user = User(
        name=name,
        email=email,
        password=hashed_pw
    )

    return create_user(db, new_user)

def login_user(db: Session, email: str, password: str):
    user = get_user_by_email(db, email)

    if not user or not verify_password(password, user.password):
        raise InvalidCredentialsException()

    return user

def list_users(db: Session):
    return get_all_users(db)


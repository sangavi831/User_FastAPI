from fastapi import FastAPI
from app.database.session import engine
from app.api.user_routes import router
from app.repositories.user_repository import get_user_by_email,create_user,get_all_users
from app.database.database import Base

Base.metadata.create_all(bind=engine)

app = FastAPI(title="User Management API")

app.include_router(router)

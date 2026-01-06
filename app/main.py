from fastapi import FastAPI
from .database import Base, engine
from .routers import auth, users
from .middleware import logging_middleware

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="User Management API (MySQL)",
    description="FastAPI CRUD + OAuth2 + MySQL + Logging",
    version="1.0.0"
)

app.middleware("http")(logging_middleware)

app.include_router(auth.router)
app.include_router(users.router)

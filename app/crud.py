from sqlalchemy.orm import Session
from .models import User
from .auth import hash_password

def create_user(db: Session, username: str, password: str):
    user = User(
        username=username,
        hashed_password=hash_password(password)
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user

def get_users(db: Session):
    return db.query(User).all()

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..schemas import UserCreate, UserResponse
from ..crud import create_user, get_users
from ..dependencies import get_db, get_current_user

router = APIRouter(prefix="/users", tags=["Users"])

@router.post(
    "/",
    response_model=UserResponse,
    summary="Create User",
    description="Create a new user"
)
def create(user: UserCreate, db: Session = Depends(get_db)):
    return create_user(db, user.username, user.password)

@router.get(
    "/",
    response_model=list[UserResponse],
    summary="List Users",
    description="Get all users (protected)"
)
def list_users(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return get_users(db)

@router.get(
    "/me",
    response_model=UserResponse,
    summary="Current User",
    description="Get logged-in user details"
)
def me(current_user=Depends(get_current_user)):
    return current_user

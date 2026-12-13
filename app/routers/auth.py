from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.user import User
from app.schemas.user import UserCreate, UserResponse,UserLogin
from app.token import create_access_token
from app.schemas.user import UserCreate, UserResponse, UserLogin, Token
from app.security import hash_password, verify_password
router = APIRouter(prefix="/auth",tags=["Authentication"])

@router.post("/register", response_model=UserResponse)
def register(user_data:UserCreate,db: Session = Depends(get_db)):
    existing_user = db.query(User).filter(User.email == user_data.email).first()
    if existing_user:
        raise HTTPException(
            status_code=400,
            detail="Email already registered"
        )
    hashed = hash_password(user_data.password)
    user_dict = user_data.model_dump(exclude={"password"})
    new_user = User(
        **user_dict,
        hashed_password=hashed
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user

@router.post("/login", response_model=Token)
def login(user_data: UserLogin, db: Session = Depends(get_db)):

    existing_user = db.query(User).filter(
        User.email == user_data.email
    ).first()

    if existing_user is None:
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password"
        )

    verify_pwd = verify_password(
        user_data.password,
        existing_user.hashed_password
    )

    if not verify_pwd:
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password"
        )
    access_token = create_access_token(
    data={"sub": str(existing_user.id)}
)

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }


    
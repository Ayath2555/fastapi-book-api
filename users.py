from fastapi import APIRouter,Depends,status,HTTPException,Query
from typing import List,Literal,Annotated
from sqlalchemy.orm import Session
from sqlalchemy import select,func
from database import get_db
from models import User
from schemas import UserCreate,UserResponse
from utils import hash_password

router=APIRouter(
    prefix="/users",
    tags=["Users"]
)

# POST /users

@router.post("/",status_code=status.HTTP_201_CREATED,response_model=UserResponse)
def user_create(user : UserCreate,db : Annotated[Session,Depends(get_db)]):
    existing=db.scalar(select(User).where(User.email==user.email))

    if existing:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail="Email already exists.")
    

    new_user=user.model_dump()
    new_user["password"]=hash_password(new_user["password"])
    new_user=User(**new_user)

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user

# GET /users

@router.get("/",status_code=status.HTTP_200_OK,response_model=List[UserResponse])
def user_get(db : Annotated[Session,Depends(get_db)]):
    users=db.scalars(select(User)).all()

    return users

# GET /users/{id}

@router.get("/{user_id}",status_code=status.HTTP_200_OK,response_model=UserResponse)
def user_get_id(user_id : int,db : Annotated[Session,Depends(get_db)]):
    user=db.scalar(select(User).where(User.id==user_id))

    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="User do not exists.")
    
    return user
    
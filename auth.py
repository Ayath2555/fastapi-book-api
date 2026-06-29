from fastapi import APIRouter,Depends,status,HTTPException,Query
from typing import List,Literal,Annotated
from sqlalchemy.orm import Session
from sqlalchemy import select,func
from database import get_db
from models import User
from schemas import Token
from utils import verify_password
from oauth2 import create_access_token
from fastapi.security import OAuth2PasswordRequestForm

router=APIRouter(
    prefix="/auth",
    tags=["Auth"]
)

# POST /login

@router.post("/login",status_code=status.HTTP_200_OK,response_model=Token)
def user_login(user_credentials : Annotated[OAuth2PasswordRequestForm,Depends()],db : Annotated[Session,Depends(get_db)]):
    user_data=db.scalar(select(User).where(User.email==user_credentials.username))

    if not user_data:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="Invalid Credentials.")
    
    if not verify_password(user_credentials.password,user_data.password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="Invalid Credentials.")
    
    #here need to create token
    access_token=create_access_token(data={"user_id":user_data.id})
    return {"access_token":access_token,"token_type":"bearer"}
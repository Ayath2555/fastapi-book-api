from pydantic import BaseModel,ConfigDict,Field,field_validator,EmailStr
from datetime import datetime


#For Books
class BookBase(BaseModel):
    title: str
    author: str
    price: float = Field(gt=0)
    stock: int = Field(ge=0)
    published_year: int

    @field_validator("published_year")
    @classmethod
    def validate_year(cls,value):
        if value > datetime.now().year:
            raise ValueError("Published year cannot be in the future")
        return value
    
class CreateBook(BookBase):
    pass

class UpdateBook(BaseModel):
    title: str | None = None
    author: str | None = None
    price: float | None = Field(default=None,gt=0)
    stock: int | None = Field(default=None,ge=0)
    published_year: int | None = None

    @field_validator("published_year")
    def validate_year(cls,value):
        if value is None:
            return value
        
        if value > datetime.now().year:
            raise ValueError("Published year cannot be in the future")
        return value

class BookResponse(BaseModel):
    id: int
    title: str
    author: str
    price: float
    stock: int
    published_year: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)

class CountRes(BaseModel):
    total_books : int

class StatsRes(BaseModel):
    total_books : int
    average_price: float
    highest_price: float
    lowest_price: float


#For Users

# id
# username
# email
# password
# created_at

class UserBase(BaseModel):
    username : str
    email : EmailStr
    password : str

class UserCreate(UserBase):
    pass

class UserResponse(BaseModel):
    id : int
    username : str
    email : EmailStr

    model_config = ConfigDict(from_attributes=True)
    
# class UserLogin(BaseModel):
#     email: EmailStr
#     password: str

class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    user_id : int
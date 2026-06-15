from pydantic import BaseModel,ConfigDict
from typing import Optional
from datetime import datetime

class CreateBook(BaseModel):
    title: str
    author: str
    price: float
    stock: int
    published_year: int

class UpdateBook(BaseModel):
    title: Optional[str] = None
    author: Optional[str] = None
    price: Optional[float] = None
    stock: Optional[int] = None
    published_year: Optional[int] = None

class BookResponse(BaseModel):
    id: int
    title: str
    author: str
    price: float
    stock: int
    published_year: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
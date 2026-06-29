from sqlalchemy import func,ForeignKey
from datetime import datetime
from sqlalchemy.orm import Mapped,mapped_column
from database import Base


#Book
# id
# title
# author
# price
# stock
# published_year
# created_at

class Book(Base):
    __tablename__='books'
    id : Mapped[int]=mapped_column(primary_key=True,autoincrement=True)
    title : Mapped[str]=mapped_column(nullable=False)
    author : Mapped[str]=mapped_column(nullable=False)
    price : Mapped[float]=mapped_column(nullable=False,default=0.0)
    stock : Mapped[int]=mapped_column(default=0)
    published_year : Mapped[int] = mapped_column(nullable=False)
    owner_id: Mapped[int] = mapped_column(ForeignKey("users.id"),nullable=False)
    created_at : Mapped[datetime] = mapped_column(server_default=func.now(),nullable=False,onupdate=func.now())


#User
# id
# username
# email
# password
# created_at

class User(Base):
    __tablename__='users'
    id : Mapped[int] = mapped_column(primary_key=True,autoincrement=True)
    username : Mapped[str] = mapped_column(nullable=False)
    email : Mapped[str] = mapped_column(nullable=False,unique=True)
    password : Mapped[str] = mapped_column(nullable=False)
    created_at : Mapped[datetime] = mapped_column(server_default=func.now(),nullable=False)
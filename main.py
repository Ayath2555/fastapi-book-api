from fastapi import FastAPI
from books import router as book_router
from users import router as user_router
from auth import router as auth_router
from database import Base,engine

app=FastAPI()

Base.metadata.create_all(engine)

app.include_router(book_router)
app.include_router(user_router)
app.include_router(auth_router)


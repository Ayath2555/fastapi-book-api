from fastapi import FastAPI
from books import router as book_router
from database import Base,engine

app=FastAPI()

Base.metadata.create_all(engine)

app.include_router(book_router)


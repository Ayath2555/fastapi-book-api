from fastapi import APIRouter,Depends,status,HTTPException,Query
from typing import List,Literal
from sqlalchemy.orm import Session
from sqlalchemy import select
from database import get_db
from models import Book
from schemas import CreateBook,BookResponse,UpdateBook

router = APIRouter(
    prefix="/books",
    tags=["Books"]
)

# @router.get("/")
# def root():
#     return {'msg':'hello,welcome read your books'}

@router.post("/",status_code=status.HTTP_201_CREATED,response_model=BookResponse)
def create_book(book : CreateBook,db : Session = Depends(get_db)):
    new_book=Book(**book.model_dump())
    db.add(new_book)
    db.commit()
    db.refresh(new_book)

    return new_book

@router.post("/bulk",status_code=status.HTTP_201_CREATED,response_model=List[BookResponse])
def create_bulk_books(books : List[CreateBook],db : Session = Depends(get_db)):
    new_books=[Book(**book.model_dump()) for book in books]
    db.add_all(new_books)
    db.commit()
    for book in new_books:
        db.refresh(book)

    return new_books

@router.get("/",status_code=status.HTTP_200_OK,response_model=List[BookResponse])
def get_books(page : int = Query(1,ge=1),limit : int = Query(10,ge=1,le=100),sort : Literal["id","title","author","published_year","price"] = "id",order : Literal["desc","asc"] = "asc", search : str | None = None,min_price : float | None = None ,max_price : float | None = None,min_year : int | None = None,max_year : int | None = None,db : Session = Depends(get_db)):
    # to set page and page limit
    skip=(page-1)*limit

    #map sort column to Book obj field
    column=getattr(Book,sort)
    query=select(Book)

    #search
    if search:
        query=query.where((Book.title.ilike(f"%{search}%")) | (Book.author.ilike(f"%{search}%")))
    
    #filter
    if min_price is not None:
        query=query.where(Book.price>=min_price)

    if max_price is not None:
        query=query.where(Book.price<=max_price)

    if min_year is not None:
        query=query.where(Book.published_year>=min_year)

    if max_year is not None:
        query=query.where(Book.published_year<=max_year)
    
    #order
    if order=="desc":
        query=query.order_by(column.desc())
    else:
        query=query.order_by(column.asc())

    #setting page & limits(Pagination)
    query=query.offset(skip).limit(limit)
    
    books=db.scalars(query).all()

    # if not books:
    #     raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"No book found")

    return books
    
# @router.get("/filter",status_code=status.HTTP_200_OK,response_model=List[BookResponse])
# def get_books_price(db : Session = Depends(get_db)):
#     query=select(Book)

#     books=db.scalars(query).all()

#     if not books:
#         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"No book found")
    
#     return books

# @router.get("/search",status_code=status.HTTP_200_OK,response_model=list[BookResponse])
# def get_contains(title : str | None = None,author : str | None = None,db : Session = Depends(get_db)):
#     query=select(Book)
#     if title is not None:
#         query=query.where(Book.title.contains(title))

#     if author is not None:
#         query=query.where(Book.author.contains(author))

#     books=db.scalars(query).all()

#     if not books:
#         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"No book found")
    
#     return books

@router.get("/{id}",status_code=status.HTTP_200_OK,response_model=BookResponse)
def get_book(id : int,db : Session = Depends(get_db)):
    book=db.scalar(select(Book).where(Book.id==id))

    if not book:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"Book not found")

    return book

@router.put("/{id}",status_code=status.HTTP_200_OK,response_model=BookResponse)
def put_book(id : int,book : UpdateBook,db : Session = Depends(get_db)):
    one_book=db.scalar(select(Book).where(Book.id==id))

    if not one_book:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"Book not found")
    
    for key, value in book.model_dump().items():
        setattr(one_book, key, value)

    db.commit()
    db.refresh(one_book)

    return one_book

@router.delete("/{id}",status_code=status.HTTP_204_NO_CONTENT)
def delete_book(id : int ,db : Session = Depends(get_db)):
    one_book=db.scalar(select(Book).where(Book.id==id))

    if not one_book:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"Book does not exist")
    
    db.delete(one_book)
    db.commit()

    return {"msg":"the book was deleted successfully"}

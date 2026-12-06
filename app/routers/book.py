from fastapi import HTTPException, Query
from sqlmodel import col, select
from app.database import get_session, SessionDep
from app.models import Book, BookUpdate, BookCreate, ReadingStatus
from sqlalchemy import text
from typing import Annotated

from fastapi import APIRouter


router = APIRouter(prefix="/books", tags=["books"])


@router.get("/healthcheck")
def healthcheck(session: SessionDep):
    db_name = session.exec(text('select db_name()')).scalar()
    return {"status": "ok", "database": db_name}

@router.get("/", response_model=list[Book])
def get_books(session: SessionDep,
               title: Annotated[str | None, Query(max_length=255)] = None,
               author: Annotated[str | None, Query(max_length=255)] = None,
               status: ReadingStatus | None = None,
               rating: Annotated[int | None, Query(ge=1, le=5)] = None) -> list[Book]:
    query = select(Book)
    if title:
        query = query.where(col(Book.title).contains(title, autoescape=True))
    if author:
        query = query.where(col(Book.author).contains(author, autoescape=True))
    if rating is not None:
        query = query.where(Book.rating == rating)
    if status is not None:
        query = query.where(Book.status == status)
    return session.exec(query).all()

@router.get("/{book_id}", response_model=Book)
def get_book(session: SessionDep, book_id: int, q: str | None = None) -> Book:
    return session.exec(select(Book).where(Book.id == book_id)).first()

@router.post("/", response_model=Book, status_code=201)
def create_book(book_in: BookCreate, session: SessionDep):
    book = Book.model_validate(book_in)
    session.add(book)
    session.commit()
    session.refresh(book)
    return book
 
@router.patch("/{book_id}", response_model=Book)
def patch_book(book_id: int, book: BookUpdate, session: SessionDep):
    db_book = session.get(Book, book_id)
    if not db_book:
        raise HTTPException(status_code=404, detail="Book not found")
    for key, value in book.model_dump(exclude_unset=True).items():
        setattr(db_book, key, value)
    session.commit()
    session.refresh(db_book)
    return db_book  

@router.delete("/{book_id}", response_model=dict)
def delete_book(book_id: int, session: SessionDep):
    db_book = session.get(Book, book_id)
    if not db_book:
        raise HTTPException(status_code=404, detail="Book not found")
    session.delete(db_book)
    session.commit()
    return {"book_id": book_id, "deleted": True}

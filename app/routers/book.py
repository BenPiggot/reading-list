from fastapi import HTTPException
from sqlmodel import select
from app.database import get_session, SessionDep
from app.models import Book, BookUpdate, BookCreate
from sqlalchemy import text

from fastapi import APIRouter


router = APIRouter(prefix="/books", tags=["books"])


@router.get("/healthcheck")
def healthcheck(session: SessionDep):
    db_name = session.exec(text('select db_name()')).scalar()
    return {"status": "ok", "database": db_name}

@router.get("/", response_model=list[Book])
def get_books(session: SessionDep, q: str | None = None) -> list[Book]:
    return session.exec(select(Book)).all()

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

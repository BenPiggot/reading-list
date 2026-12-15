from fastapi import HTTPException, Query
from sqlmodel import col, func, select
from app.database import SessionDep
from app.dependencies import CurrentUser
from app.models import Book, Tag
from app.schemas import BookPage, BookUpdate, BookCreate, BookFilterParams
from app.crud import get_user_book, get_user_tag, user_books
from sqlalchemy import text
from typing import Annotated

from fastapi import APIRouter


router = APIRouter(prefix="/books", tags=["books"])

@router.get("/healthcheck")
def healthcheck(session: SessionDep):
    db_name = session.exec(text('select db_name()')).scalar()
    return {"status": "ok", "database": db_name}

@router.get("/", response_model=BookPage)
def get_books(session: SessionDep,
            user: CurrentUser,
            filters: Annotated[BookFilterParams, Query()]) -> BookPage:
    query = user_books(user)
    if filters.title:
        query = query.where(col(Book.title).contains(filters.title, autoescape=True))
    if filters.author:
        query = query.where(col(Book.author).contains(filters.author, autoescape=True))
    if filters.rating is not None:
        query = query.where(Book.rating == filters.rating)
    if filters.status is not None:
        query = query.where(Book.status == filters.status)

    total = session.exec(select(func.count()).select_from(query.subquery())).one()

    page_query = (
        query.order_by(col(Book.rating).desc(), col(Book.id))
        .offset(filters.offset )
        .limit(filters.limit if filters else 100)
    )

    books = session.exec(page_query).all()
    return BookPage(books=books, total=total, limit=filters.limit, offset=filters.offset )

@router.get("/{book_id}", response_model=Book)
def get_book(session: SessionDep, user: CurrentUser, book_id: int) -> Book:
    book = get_user_book(session, user, book_id)
    if not book:
        raise HTTPException(status_code=404, detail="Book for this user not found")
    return book

@router.post("/", response_model=Book, status_code=201)
def create_book(book_in: BookCreate, session: SessionDep, user: CurrentUser):
    book = Book.model_validate(book_in, update={"user_id": user.id})
    session.add(book)
    session.commit()
    session.refresh(book)
    return book
 
@router.patch("/{book_id}", response_model=Book)
def patch_book(book_id: int, book: BookUpdate, session: SessionDep, user: CurrentUser):
    db_book = get_user_book(session, user, book_id)
    if not db_book:
        raise HTTPException(status_code=404, detail="Book not found")
    for key, value in book.model_dump(exclude_unset=True).items():
        setattr(db_book, key, value)
    session.commit()
    session.refresh(db_book)
    return db_book  

@router.delete("/{book_id}", response_model=dict)
def delete_book(book_id: int, session: SessionDep, user: CurrentUser):
    db_book = get_user_book(session, user, book_id)
    if not db_book:
        raise HTTPException(status_code=404, detail="Book not found")
    session.delete(db_book)
    session.commit()
    return {"book_id": book_id, "deleted": True}

@router.put("/{book_id}/tags/{tag_id}")
def update_book_tag(book_id: int, tag_id: int, session: SessionDep, user: CurrentUser):
    book = get_user_book(session, user, book_id)
    tag = get_user_tag(session, user, tag_id)
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    if not tag:
        raise HTTPException(status_code=404, detail="Tag not found")
    if tag not in book.tags:
        book.tags.append(tag)
    session.commit()
    return book

@router.delete("/{book_id}/tags/{tag_id}")
def delete_book_tag(book_id: int, tag_id: int, session: SessionDep, user: CurrentUser):
    book = get_user_book(session, user, book_id)
    tag = get_user_tag(session, user, tag_id)
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    if not tag:
        raise HTTPException(status_code=404, detail="Tag not found")
    if tag in book.tags:
        book.tags.remove(tag)
    session.commit()
    return book
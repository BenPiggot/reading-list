from sqlmodel import select
from app.database import SessionDep
from app.dependencies import CurrentUser
from app.models import Book, Tag

def user_books(user: CurrentUser):
    return select(Book).where(Book.user_id == user.id)

def get_user_book(session: SessionDep, user: CurrentUser, book_id: int) -> Book | None:
    book = session.get(Book, book_id)
    return book if book and book.user_id == user.id else None

def user_tags(user: CurrentUser):
    return select(Tag).where(Tag.user_id == user.id)

def get_user_tag(session: SessionDep, user: CurrentUser, tag_id: int) -> Tag | None:
    tag = session.get(Tag, tag_id)
    return tag if tag and tag.user_id == user.id else None
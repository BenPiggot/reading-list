from fastapi import HTTPException, Query
from sqlmodel import col, func, select
from app.crud import get_user_tag, user_books, user_tags
from app.database import SessionDep
from app.dependencies import CurrentUser
from app.models import Book, BookTagLink, Tag, User
from app.schemas import TagPage, TagCreate
from typing import Annotated

from fastapi import APIRouter

from app.schemas import TagFilterParams


router = APIRouter(prefix="/tags", tags=["tags"])

@router.get("/")
def get_tags(session: SessionDep, 
             user: CurrentUser,
             filters: Annotated[TagFilterParams, Query()]) -> TagPage:
    query = user_tags(user)
    if filters and filters.name:
        query = query.where(col(Tag.name).contains(filters.name, autoescape=True))

    page_query = (
        query.order_by(col(Tag.name).asc(), col(Tag.id))
        .offset(filters.offset )
        .limit(filters.limit if filters else 100)
    )
    
    total = session.exec(select(func.count()).select_from(query.subquery())).one()
    tags = session.exec(page_query).all()
    return TagPage(tags=tags, total=total, limit=filters.limit, offset=filters.offset)

@router.post("/", response_model=Tag, status_code=201)
def create_tag(tag_in: TagCreate, session: SessionDep, user: CurrentUser) -> Tag:
    if session.exec(user_tags(user).where(Tag.name == tag_in.name)).first():
        raise HTTPException(status_code=409, detail="Tag with this name already exists for this user")
    tag = Tag.model_validate(tag_in, update={"user_id": user.id})
    session.add(tag)
    session.commit()
    session.refresh(tag)
    return tag

@router.get("/{tag_id}/books", response_model=list[Book])
def get_books_with_tag(tag_id: int, session: SessionDep, user: CurrentUser) -> list[Book]:
    tag = get_user_tag(session, user, tag_id)
    if not tag:
        raise HTTPException(status_code=404, detail="Tag not found")
    query = user_books(user).join(BookTagLink).where(BookTagLink.tag_id == tag_id)
    return session.exec(query).all()

@router.delete("/{tag_id}", status_code=204)
def delete_tag(tag_id: int, session: SessionDep, user: CurrentUser):
    tag = get_user_tag(session, user, tag_id)
    if not tag:
        raise HTTPException(status_code=404, detail="Tag not found")
    session.delete(tag)
    session.commit()

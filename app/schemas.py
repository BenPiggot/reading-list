from pydantic import BaseModel, EmailStr, Field
from sqlmodel import  SQLModel
from app.models import ReadingStatus, Book, Tag


class BookCreate(SQLModel):
    title: str = Field(..., max_length=255)
    author: str = Field(..., max_length=255)
    description: str | None = Field(None, max_length=1000)
    status: ReadingStatus = Field(default=ReadingStatus.want_to_read)
    rating: int | None = Field(None, ge=1, le=5)

class BookUpdate(SQLModel):
    title: str | None = Field(None, max_length=255)
    author: str | None = Field(None, max_length=255)
    description: str | None = Field(None, max_length=1000)
    status: ReadingStatus | None = Field(None)
    rating: int | None = Field(None, ge=1, le=5)

class BookFilterParams(BaseModel):
    title: str | None = Field(None, max_length=255)
    author: str | None = Field(None, max_length=255)
    status: ReadingStatus | None = Field(None)
    rating: int | None = Field(None, ge=1, le=5)
    limit: int = Field(100, gt=0, le=100)
    offset: int = Field(0, ge=0)

class BookPage(BaseModel):
    books: list[Book]
    total: int
    limit: int
    offset: int

class TagFilterParams(BaseModel):
    name: str | None = Field(None, max_length=255) 
    limit: int = Field(100, gt=0, le=100)
    offset: int = Field(0, ge=0)

class TagPage(BaseModel):
    tags: list[Tag]
    total: int
    limit: int
    offset: int

class TagCreate(SQLModel):
    name: str = Field(..., max_length=50)

class TagUpdate(SQLModel):
    name: str | None = Field(None, max_length=50)

class UserCreate(BaseModel):
    password: str = Field(min_length=6)
    email: EmailStr

class UserPublic(SQLModel):
    id: int
    email: str
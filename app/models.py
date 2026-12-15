from datetime import timezone, datetime
from enum import Enum

from sqlmodel import Relationship, SQLModel, Field
from sqlalchemy import UniqueConstraint


class User(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    email: str = Field(max_length=255, unique=True, index=True)
    hashed_password: str = Field(max_length=255)

class Token(SQLModel):
    access_token: str
    token_type: str = "bearer"

class ReadingStatus(str, Enum):
    want_to_read = "want_to_read"
    reading = "reading"
    finished = "finished"

class BookTagLink(SQLModel, table=True):
    book_id: int = Field(foreign_key="book.id", primary_key=True)
    tag_id: int = Field(foreign_key="tag.id", primary_key=True)

class Book(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    title: str = Field(..., max_length=255)
    author: str = Field(..., max_length=255)
    description: str | None = Field(None, max_length=1000)
    status: ReadingStatus = Field(default=ReadingStatus.want_to_read)
    rating: int | None = Field(None, ge=1, le=5)
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc),
        sa_column_kwargs={"onupdate": lambda: datetime.now(timezone.utc)}
    )
    user_id: int = Field(foreign_key="user.id", index=True)

    tags: list["Tag"] = Relationship(back_populates="books", link_model=BookTagLink)

    def update_timestamp(self):
        self.updated_at = datetime.now(timezone.utc)


class Tag(SQLModel, table=True):
    __table_args__ = (UniqueConstraint("name", "user_id", name="unique_tag_user"),)
    id: int | None = Field(default=None, primary_key=True)
    name: str = Field(max_length=50, unique=True)
    user_id: int = Field(foreign_key="user.id", index=True)


    books: list[Book] = Relationship(back_populates="tags", link_model=BookTagLink)



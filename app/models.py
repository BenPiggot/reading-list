from datetime import timezone, datetime
from enum import Enum

from sqlmodel import SQLModel, Field

class ReadingStatus(str, Enum):
    want_to_read = "want_to_read"
    reading = "reading"
    finished = "finished"

class Book(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    title: str = Field(..., max_length=255)
    author: str = Field(..., max_length=255)
    description: str | None = Field(None, max_length=1000)
    status: ReadingStatus = Field(default=ReadingStatus.want_to_read)
    rating: int | None = Field(None, ge=1, le=5)
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

    def update_timestamp(self):
        self.updated_at = datetime.now(timezone.utc)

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

    def update_timestamp(self):
        self.updated_at = datetime.now(timezone.utc)
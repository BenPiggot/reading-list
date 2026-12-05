from pydantic import BaseModel, Field

class Book(BaseModel):
    id: int
    title: str = Field(..., max_length=255)
    author: str = Field(..., max_length=255)
    description: str | None = Field(None, max_length=1000)


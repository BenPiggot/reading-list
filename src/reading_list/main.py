from fastapi import FastAPI
from reading_list.models import Book

app = FastAPI()

@app.get("/")
def read_root():
    return {"Hello": "World"}

@app.get("/books/{book_id}")
def get_book(book_id: int, q: str | None = None):
    return {"book_id": book_id, "q": q}

@app.put("/books/{book_id}")
def update_book(book_id: int, book: Book):
    return {"book_id": book_id, "title": book.title, "author": book.author, "description": book.description}
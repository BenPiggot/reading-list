from fastapi import FastAPI
 
from app.routers.book import router as book_router
from app.routers.tag import router as tag_router
from app.routers.auth import router as auth_router

app = FastAPI()

app.include_router(book_router)
app.include_router(tag_router)
app.include_router(auth_router)
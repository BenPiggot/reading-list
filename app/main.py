from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.routing import APIRoute


from app.config import settings 
from app.routers.book import router as book_router
from app.routers.tag import router as tag_router
from app.routers.auth import router as auth_router

def use_route_name(route: APIRoute) -> str:
    return route.name

app = FastAPI(generate_unique_id_function=use_route_name)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[settings.FRONTEND_HOST],
    allow_methods=["*"],
    allow_headers=["*"]
)

app.include_router(book_router)
app.include_router(tag_router)
app.include_router(auth_router)
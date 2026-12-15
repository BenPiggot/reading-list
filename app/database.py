from typing import Annotated, TypeAlias

from sqlmodel import Session, create_engine
from collections.abc import Generator
from fastapi import Depends
from app.config import settings


engine = create_engine(
    settings.DATABASE_URL,
    pool_pre_ping=True,
    pool_recycle=1800,
    connect_args={"timeout": 60},
    echo=settings.FASTAPI_ENV == "development"
)

def get_session() -> Generator[Session, None, None]:
    with Session(engine) as session:
        yield session

SessionDep: TypeAlias = Annotated[Session, Depends(get_session)]
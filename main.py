from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.exceptions import RequestValidationError
from fastapi.staticfiles import StaticFiles
from starlette.exceptions import HTTPException as StarletteHTTPException

from core.exceptions import AppError

from core.database import Base, engine
from core.error_handlers import (
    general_http_exception_handler,
    validation_exception_handler,
    app_error_handler
)
from posts.pages import router as posts_pages
from posts.routers import router as posts_router
from users.pages import router as users_pages
from users.routers import router as users_router


@asynccontextmanager
async def lifespan(_app: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield

    await engine.dispose()


app = FastAPI(lifespan=lifespan)

app.include_router(posts_router, prefix="/api/posts",tags=["posts"])
app.include_router(posts_pages)
app.include_router(users_router, prefix="/api/users",tags=["users"])
app.include_router(users_pages)


app.mount("/static", StaticFiles(directory="static"), name="static")

app.mount("/media", StaticFiles(directory="media"), name="media")


app.add_exception_handler(StarletteHTTPException, general_http_exception_handler)
app.add_exception_handler(RequestValidationError, validation_exception_handler)
app.add_exception_handler(AppError, app_error_handler)

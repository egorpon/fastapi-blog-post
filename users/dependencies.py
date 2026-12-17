from typing import Annotated

from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from core.dependencies import get_db
from users.repository import UserRepository
from users.sqlalchemy_repository import SqlAlchemyUserRepository


def get_user_repo(db: Annotated[AsyncSession, Depends(get_db)]) -> UserRepository:
    return SqlAlchemyUserRepository(db=db)
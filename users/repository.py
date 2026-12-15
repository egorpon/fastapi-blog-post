from users.models import User
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from core.repository import AbstractRepository
from users.schemas import UserCreate, UserUpdate
from abc import abstractmethod


class UserRepository(AbstractRepository[User, UserCreate, UserUpdate]):
    @abstractmethod
    async def get_by_email(self, email: str) -> User | None: ...

    @abstractmethod
    async def get_by_username(self, username: str) -> User | None: ...
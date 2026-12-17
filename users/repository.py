from abc import abstractmethod

from core.repository import AbstractRepository
from users.models import User
from users.schemas import UserCreate, UserUpdate


class UserRepository(AbstractRepository[User, UserCreate, UserUpdate]):
    @abstractmethod
    async def get_by_email(self, email: str) -> User | None: ...

    @abstractmethod
    async def get_by_username(self, username: str) -> User | None: ...
from users.models import User
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from users.repository import UserRepository
from users.schemas import UserCreate, UserUpdate
from abc import abstractmethod


class SqlAlchemyUserRepository(UserRepository):
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_by_id(self, user_id: int) -> User | None:
        result = await self.db.execute(select(User).where(User.id == user_id))
        return result.scalar_one_or_none()

    async def get_by_email(self, email: str) -> User | None:
        result = await self.db.execute(select(User).where(User.email == email))
        return result.scalar_one_or_none()

    async def get_by_username(self, username: str) -> User | None:
        result = await self.db.execute(select(User).where(User.username == username))
        return result.scalar_one_or_none()

    async def create(self, data: UserCreate) -> User:
        user = User(**data.model_dump())
        self.db.add(user)
        await self.db.flush()
        return user

    async def update(self, user_id: int, data: UserUpdate) -> User | None:
        user = await self.get_by_id(user_id=user_id)

        if user is None:
            return None

        for field, value in data.model_dump(exclude_unset=True).items():
            setattr(user, field, value)

        await self.db.flush()
        return user

    async def delete(self, user_id: int) -> bool:
        user = await self.get_by_id(user_id=user_id)

        if user is None:
            return False

        await self.db.delete(user)
        await self.db.flush()
        return True

from users.repository import UserRepository
from users.schemas import UserCreate
from users.models import User

class UserService:

    def __init__(self, repo: UserRepository):
        self.repo = repo

    async def register(self, data: UserCreate) -> User:
        ...
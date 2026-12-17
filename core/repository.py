from abc import ABC, abstractmethod

from pydantic import BaseModel


class AbstractRepository[ModelT, CreateT: BaseModel, UpdateT: BaseModel](ABC):
    @abstractmethod
    async def get_by_id(self, entity_id: int) -> ModelT | None:
        ...

    @abstractmethod
    async def create(self, data: CreateT) -> ModelT:
        ...

    @abstractmethod
    async def update(self, entity_id: int, data: UpdateT) -> ModelT | None:
        ...

    @abstractmethod
    async def delete(self, entity_id: int) -> bool:
        ...

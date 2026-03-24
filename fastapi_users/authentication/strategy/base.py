from typing import Generic, Protocol
from fastapi_users import models
from fastapi_users.manager import BaseUserManager

class StrategyDestroyNotSupportedError(Exception):
    pass

class Strategy(Protocol, Generic[models.UP, models.ID]):

    async def read_token(self, token: str | None, user_manager: BaseUserManager[models.UP, models.ID]) -> models.UP | None:
        pass

    async def write_token(self, user: models.UP) -> str:
        pass

    async def destroy_token(self, token: str, user: models.UP) -> None:
        pass
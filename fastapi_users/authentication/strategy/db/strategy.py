import secrets
from datetime import datetime, timedelta, timezone
from typing import Any, Generic
from fastapi_users import exceptions, models
from fastapi_users.authentication.strategy.base import Strategy
from fastapi_users.authentication.strategy.db.adapter import AccessTokenDatabase
from fastapi_users.authentication.strategy.db.models import AP
from fastapi_users.manager import BaseUserManager

class DatabaseStrategy(Strategy[models.UP, models.ID], Generic[models.UP, models.ID, AP]):

    def __init__(self, database: AccessTokenDatabase[AP], lifetime_seconds: int | None=None):
        self.database = database
        self.lifetime_seconds = lifetime_seconds

    async def read_token(self, token: str | None, user_manager: BaseUserManager[models.UP, models.ID]) -> models.UP | None:
        pass

    async def write_token(self, user: models.UP) -> str:
        pass

    async def destroy_token(self, token: str, user: models.UP) -> None:
        pass

    def _create_access_token_dict(self, user: models.UP) -> dict[str, Any]:
        pass
from typing import Generic
import jwt
from fastapi_users import exceptions, models
from fastapi_users.authentication.strategy.base import Strategy, StrategyDestroyNotSupportedError
from fastapi_users.jwt import SecretType, decode_jwt, generate_jwt
from fastapi_users.manager import BaseUserManager

class JWTStrategyDestroyNotSupportedError(StrategyDestroyNotSupportedError):

    def __init__(self) -> None:
        message = "A JWT can't be invalidated: it's valid until it expires."
        super().__init__(message)

class JWTStrategy(Strategy[models.UP, models.ID], Generic[models.UP, models.ID]):

    def __init__(self, secret: SecretType, lifetime_seconds: int | None, token_audience: list[str]=['fastapi-users:auth'], algorithm: str='HS256', public_key: SecretType | None=None):
        self.secret = secret
        self.lifetime_seconds = lifetime_seconds
        self.token_audience = token_audience
        self.algorithm = algorithm
        self.public_key = public_key

    @property
    def encode_key(self) -> SecretType:
        pass

    @property
    def decode_key(self) -> SecretType:
        pass

    async def read_token(self, token: str | None, user_manager: BaseUserManager[models.UP, models.ID]) -> models.UP | None:
        pass

    async def write_token(self, user: models.UP) -> str:
        pass

    async def destroy_token(self, token: str, user: models.UP) -> None:
        pass
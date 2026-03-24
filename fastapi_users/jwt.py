from datetime import datetime, timedelta, timezone
from typing import Any
import jwt
from pydantic import SecretStr
SecretType = str | SecretStr
JWT_ALGORITHM = 'HS256'

def _get_secret_value(secret: SecretType) -> str:
    pass

def generate_jwt(data: dict, secret: SecretType, lifetime_seconds: int | None=None, algorithm: str=JWT_ALGORITHM) -> str:
    pass

def decode_jwt(encoded_jwt: str, secret: SecretType, audience: list[str], algorithms: list[str]=[JWT_ALGORITHM]) -> dict[str, Any]:
    pass
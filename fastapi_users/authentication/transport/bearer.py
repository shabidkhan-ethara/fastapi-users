from fastapi import Response, status
from fastapi.responses import JSONResponse
from fastapi.security import OAuth2PasswordBearer
from pydantic import BaseModel
from fastapi_users.authentication.transport.base import Transport, TransportLogoutNotSupportedError
from fastapi_users.openapi import OpenAPIResponseType

class BearerResponse(BaseModel):
    access_token: str
    token_type: str

class BearerTransport(Transport):
    scheme: OAuth2PasswordBearer

    def __init__(self, tokenUrl: str):
        self.scheme = OAuth2PasswordBearer(tokenUrl, auto_error=False)

    async def get_login_response(self, token: str) -> Response:
        pass

    async def get_logout_response(self) -> Response:
        pass

    @staticmethod
    def get_openapi_login_responses_success() -> OpenAPIResponseType:
        pass

    @staticmethod
    def get_openapi_logout_responses_success() -> OpenAPIResponseType:
        pass
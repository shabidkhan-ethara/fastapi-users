from typing import Literal
from fastapi import Response, status
from fastapi.security import APIKeyCookie
from fastapi_users.authentication.transport.base import Transport
from fastapi_users.openapi import OpenAPIResponseType

class CookieTransport(Transport):
    scheme: APIKeyCookie

    def __init__(self, cookie_name: str='fastapiusersauth', cookie_max_age: int | None=None, cookie_path: str='/', cookie_domain: str | None=None, cookie_secure: bool=True, cookie_httponly: bool=True, cookie_samesite: Literal['lax', 'strict', 'none']='lax'):
        self.cookie_name = cookie_name
        self.cookie_max_age = cookie_max_age
        self.cookie_path = cookie_path
        self.cookie_domain = cookie_domain
        self.cookie_secure = cookie_secure
        self.cookie_httponly = cookie_httponly
        self.cookie_samesite = cookie_samesite
        self.scheme = APIKeyCookie(name=self.cookie_name, auto_error=False)

    async def get_login_response(self, token: str) -> Response:
        pass

    async def get_logout_response(self) -> Response:
        pass

    def _set_login_cookie(self, response: Response, token: str) -> Response:
        pass

    def _set_logout_cookie(self, response: Response) -> Response:
        pass

    @staticmethod
    def get_openapi_login_responses_success() -> OpenAPIResponseType:
        pass

    @staticmethod
    def get_openapi_logout_responses_success() -> OpenAPIResponseType:
        pass
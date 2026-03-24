import secrets
from typing import Literal
import jwt
from fastapi import APIRouter, Depends, HTTPException, Query, Request, Response, status
from httpx_oauth.integrations.fastapi import OAuth2AuthorizeCallback
from httpx_oauth.oauth2 import BaseOAuth2, OAuth2Token
from pydantic import BaseModel
from fastapi_users import models, schemas
from fastapi_users.authentication import AuthenticationBackend, Authenticator, Strategy
from fastapi_users.exceptions import UserAlreadyExists
from fastapi_users.jwt import SecretType, decode_jwt, generate_jwt
from fastapi_users.manager import BaseUserManager, UserManagerDependency
from fastapi_users.router.common import ErrorCode, ErrorModel
STATE_TOKEN_AUDIENCE = 'fastapi-users:oauth-state'
CSRF_TOKEN_KEY = 'csrftoken'
CSRF_TOKEN_COOKIE_NAME = 'fastapiusersoauthcsrf'

class OAuth2AuthorizeResponse(BaseModel):
    authorization_url: str

def generate_state_token(data: dict[str, str], secret: SecretType, lifetime_seconds: int=3600) -> str:
    pass

def generate_csrf_token() -> str:
    pass

def get_oauth_router(oauth_client: BaseOAuth2, backend: AuthenticationBackend[models.UP, models.ID], get_user_manager: UserManagerDependency[models.UP, models.ID], state_secret: SecretType, redirect_url: str | None=None, associate_by_email: bool=False, is_verified_by_default: bool=False, *, csrf_token_cookie_name: str=CSRF_TOKEN_COOKIE_NAME, csrf_token_cookie_path: str='/', csrf_token_cookie_domain: str | None=None, csrf_token_cookie_secure: bool=True, csrf_token_cookie_httponly: bool=True, csrf_token_cookie_samesite: Literal['lax', 'strict', 'none']='lax') -> APIRouter:
    """Generate a router with the OAuth routes."""
    pass

def get_oauth_associate_router(oauth_client: BaseOAuth2, authenticator: Authenticator[models.UP, models.ID], get_user_manager: UserManagerDependency[models.UP, models.ID], user_schema: type[schemas.U], state_secret: SecretType, redirect_url: str | None=None, requires_verification: bool=False, *, csrf_token_cookie_name: str=CSRF_TOKEN_COOKIE_NAME, csrf_token_cookie_path: str='/', csrf_token_cookie_domain: str | None=None, csrf_token_cookie_secure: bool=True, csrf_token_cookie_httponly: bool=True, csrf_token_cookie_samesite: Literal['lax', 'strict', 'none']='lax') -> APIRouter:
    """Generate a router with the OAuth routes to associate an authenticated user."""
    pass
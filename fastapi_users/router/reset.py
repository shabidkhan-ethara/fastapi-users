from fastapi import APIRouter, Body, Depends, HTTPException, Request, status
from pydantic import EmailStr
from fastapi_users import exceptions, models
from fastapi_users.manager import BaseUserManager, UserManagerDependency
from fastapi_users.openapi import OpenAPIResponseType
from fastapi_users.router.common import ErrorCode, ErrorModel
RESET_PASSWORD_RESPONSES: OpenAPIResponseType = {status.HTTP_400_BAD_REQUEST: {'model': ErrorModel, 'content': {'application/json': {'examples': {ErrorCode.RESET_PASSWORD_BAD_TOKEN: {'summary': 'Bad or expired token.', 'value': {'detail': ErrorCode.RESET_PASSWORD_BAD_TOKEN}}, ErrorCode.RESET_PASSWORD_INVALID_PASSWORD: {'summary': 'Password validation failed.', 'value': {'detail': {'code': ErrorCode.RESET_PASSWORD_INVALID_PASSWORD, 'reason': 'Password should be at least 3 characters'}}}}}}}}

def get_reset_password_router(get_user_manager: UserManagerDependency[models.UP, models.ID]) -> APIRouter:
    """Generate a router with the reset password routes."""
    pass
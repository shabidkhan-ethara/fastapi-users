from fastapi import APIRouter, Body, Depends, HTTPException, Request, status
from pydantic import EmailStr
from fastapi_users import exceptions, models, schemas
from fastapi_users.manager import BaseUserManager, UserManagerDependency
from fastapi_users.router.common import ErrorCode, ErrorModel

def get_verify_router(get_user_manager: UserManagerDependency[models.UP, models.ID], user_schema: type[schemas.U]):
    pass
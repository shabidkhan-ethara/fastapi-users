import uuid
from typing import Any, Generic
import jwt
from fastapi import Request, Response
from fastapi.security import OAuth2PasswordRequestForm
from fastapi_users import exceptions, models, schemas
from fastapi_users.db import BaseUserDatabase
from fastapi_users.jwt import SecretType, decode_jwt, generate_jwt
from fastapi_users.password import PasswordHelper, PasswordHelperProtocol
from fastapi_users.types import DependencyCallable
RESET_PASSWORD_TOKEN_AUDIENCE = 'fastapi-users:reset'
VERIFY_USER_TOKEN_AUDIENCE = 'fastapi-users:verify'

class BaseUserManager(Generic[models.UP, models.ID]):
    """
    User management logic.

    :attribute reset_password_token_secret: Secret to encode reset password token.
    :attribute reset_password_token_lifetime_seconds: Lifetime of reset password token.
    :attribute reset_password_token_audience: JWT audience of reset password token.
    :attribute verification_token_secret: Secret to encode verification token.
    :attribute verification_token_lifetime_seconds: Lifetime of verification token.
    :attribute verification_token_audience: JWT audience of verification token.

    :param user_db: Database adapter instance.
    """
    reset_password_token_secret: SecretType
    reset_password_token_lifetime_seconds: int = 3600
    reset_password_token_audience: str = RESET_PASSWORD_TOKEN_AUDIENCE
    verification_token_secret: SecretType
    verification_token_lifetime_seconds: int = 3600
    verification_token_audience: str = VERIFY_USER_TOKEN_AUDIENCE
    user_db: BaseUserDatabase[models.UP, models.ID]
    password_helper: PasswordHelperProtocol

    def __init__(self, user_db: BaseUserDatabase[models.UP, models.ID], password_helper: PasswordHelperProtocol | None=None):
        self.user_db = user_db
        if password_helper is None:
            self.password_helper = PasswordHelper()
        else:
            self.password_helper = password_helper

    def parse_id(self, value: Any) -> models.ID:
        """
        Parse a value into a correct models.ID instance.

        :param value: The value to parse.
        :raises InvalidID: The models.ID value is invalid.
        :return: A models.ID object.
        """
        pass

    async def get(self, id: models.ID) -> models.UP:
        """
        Get a user by id.

        :param id: Id of the user to retrieve.
        :raises UserNotExists: The user does not exist.
        :return: A user of type models.UP.
        """
        pass

    async def get_by_email(self, user_email: str) -> models.UP:
        """
        Get a user by e-mail.

        :param user_email: E-mail of the user to retrieve.
        :raises UserNotExists: The user does not exist.
        :return: A user of type models.UP.
        """
        pass

    async def get_by_oauth_account(self, oauth: str, account_id: str) -> models.UP:
        """
        Get a user by OAuth account.

        :param oauth: Name of the OAuth client.
        :param account_id: Id of the account on the external OAuth service.
        :raises UserNotExists: The user does not exist.
        :return: A user of type models.UP.
        """
        pass

    async def create(self, user_create: schemas.UC, safe: bool=False, request: Request | None=None) -> models.UP:
        """
        Create a user in database.

        Triggers the on_after_register handler on success.

        :param user_create: The UserCreate model to create.
        :param safe: If True, sensitive values like is_superuser or is_verified
        will be ignored during the creation, defaults to False.
        :param request: Optional FastAPI request that
        triggered the operation, defaults to None.
        :raises UserAlreadyExists: A user already exists with the same e-mail.
        :return: A new user of type models.UP.
        """
        pass

    async def oauth_callback(self: 'BaseUserManager[models.UOAP, models.ID]', oauth_name: str, access_token: str, account_id: str, account_email: str, expires_at: int | None=None, refresh_token: str | None=None, request: Request | None=None, *, associate_by_email: bool=False, is_verified_by_default: bool=False) -> models.UOAP:
        """
        Handle the callback after a successful OAuth authentication.

        If the user already exists with this OAuth account, the token is updated.

        If a user with the same e-mail already exists and `associate_by_email` is True,
        the OAuth account is associated to this user.
        Otherwise, the `UserNotExists` exception is raised.

        If the user does not exist, it is created and the on_after_register handler
        is triggered.

        :param oauth_name: Name of the OAuth client.
        :param access_token: Valid access token for the service provider.
        :param account_id: Id of the account on the external OAuth service.
        :param account_email: E-mail of the user on the service provider.
        :param expires_at: Optional timestamp at which the access token expires.
        :param refresh_token: Optional refresh token to get a
        fresh access token from the service provider.
        :param request: Optional FastAPI request that
        triggered the operation, defaults to None
        :param associate_by_email: If True, any existing user with the same
        e-mail address will be associated to this user. Defaults to False.
        :param is_verified_by_default: If True, the `is_verified` flag will be
        set to `True` on newly created user. Make sure the OAuth Provider you're
        using does verify the email address before enabling this flag.
        Defaults to False.
        :return: A user of type models.UOAP.
        """
        pass

    async def oauth_associate_callback(self: 'BaseUserManager[models.UOAP, models.ID]', user: models.UOAP, oauth_name: str, access_token: str, account_id: str, account_email: str, expires_at: int | None=None, refresh_token: str | None=None, request: Request | None=None) -> models.UOAP:
        """
        Handle the callback after a successful OAuth association.

        We add this new OAuth account to the given user.

        :param oauth_name: Name of the OAuth client.
        :param access_token: Valid access token for the service provider.
        :param account_id: Id of the account on the external OAuth service.
        :param account_email: E-mail of the user on the service provider.
        :param expires_at: Optional timestamp at which the access token expires.
        :param refresh_token: Optional refresh token to get a
        fresh access token from the service provider.
        :param request: Optional FastAPI request that
        triggered the operation, defaults to None
        :return: A user of type models.UOAP.
        """
        pass

    async def request_verify(self, user: models.UP, request: Request | None=None) -> None:
        """
        Start a verification request.

        Triggers the on_after_request_verify handler on success.

        :param user: The user to verify.
        :param request: Optional FastAPI request that
        triggered the operation, defaults to None.
        :raises UserInactive: The user is inactive.
        :raises UserAlreadyVerified: The user is already verified.
        """
        pass

    async def verify(self, token: str, request: Request | None=None) -> models.UP:
        """
        Validate a verification request.

        Changes the is_verified flag of the user to True.

        Triggers the on_after_verify handler on success.

        :param token: The verification token generated by request_verify.
        :param request: Optional FastAPI request that
        triggered the operation, defaults to None.
        :raises InvalidVerifyToken: The token is invalid or expired.
        :raises UserAlreadyVerified: The user is already verified.
        :return: A verified user of type models.UP.
        """
        pass

    async def forgot_password(self, user: models.UP, request: Request | None=None) -> None:
        """
        Start a forgot password request.

        Triggers the on_after_forgot_password handler on success.

        :param user: The user that forgot its password.
        :param request: Optional FastAPI request that
        triggered the operation, defaults to None.
        :raises UserInactive: The user is inactive.
        """
        pass

    async def reset_password(self, token: str, password: str, request: Request | None=None) -> models.UP:
        """
        Reset the password of a user.

        Triggers the on_after_reset_password handler on success.

        :param token: The token generated by forgot_password.
        :param password: The new password to set.
        :param request: Optional FastAPI request that
        triggered the operation, defaults to None.
        :raises InvalidResetPasswordToken: The token is invalid or expired.
        :raises UserInactive: The user is inactive.
        :raises InvalidPasswordException: The password is invalid.
        :return: The user of type models.UP with updated password.
        """
        pass

    async def update(self, user_update: schemas.UU, user: models.UP, safe: bool=False, request: Request | None=None) -> models.UP:
        """
        Update a user.

        Triggers the on_after_update handler on success

        :param user_update: The UserUpdate model containing
        the changes to apply to the user.
        :param user: The current user to update.
        :param safe: If True, sensitive values like is_superuser or is_verified
        will be ignored during the update, defaults to False
        :param request: Optional FastAPI request that
        triggered the operation, defaults to None.
        :return: The updated user of type models.UP.
        """
        pass

    async def delete(self, user: models.UP, request: Request | None=None) -> None:
        """
        Delete a user.

        :param user: The user to delete.
        :param request: Optional FastAPI request that
        triggered the operation, defaults to None.
        """
        pass

    async def validate_password(self, password: str, user: schemas.UC | models.UP) -> None:
        """
        Validate a password.

        *You should overload this method to add your own validation logic.*

        :param password: The password to validate.
        :param user: The user associated to this password.
        :raises InvalidPasswordException: The password is invalid.
        :return: None if the password is valid.
        """
        pass

    async def on_after_register(self, user: models.UP, request: Request | None=None) -> None:
        """
        Perform logic after successful user registration.

        *You should overload this method to add your own logic.*

        :param user: The registered user
        :param request: Optional FastAPI request that
        triggered the operation, defaults to None.
        """
        pass

    async def on_after_update(self, user: models.UP, update_dict: dict[str, Any], request: Request | None=None) -> None:
        """
        Perform logic after successful user update.

        *You should overload this method to add your own logic.*

        :param user: The updated user
        :param update_dict: Dictionary with the updated user fields.
        :param request: Optional FastAPI request that
        triggered the operation, defaults to None.
        """
        pass

    async def on_after_request_verify(self, user: models.UP, token: str, request: Request | None=None) -> None:
        """
        Perform logic after successful verification request.

        *You should overload this method to add your own logic.*

        :param user: The user to verify.
        :param token: The verification token.
        :param request: Optional FastAPI request that
        triggered the operation, defaults to None.
        """
        pass

    async def on_after_verify(self, user: models.UP, request: Request | None=None) -> None:
        """
        Perform logic after successful user verification.

        *You should overload this method to add your own logic.*

        :param user: The verified user.
        :param request: Optional FastAPI request that
        triggered the operation, defaults to None.
        """
        pass

    async def on_after_forgot_password(self, user: models.UP, token: str, request: Request | None=None) -> None:
        """
        Perform logic after successful forgot password request.

        *You should overload this method to add your own logic.*

        :param user: The user that forgot its password.
        :param token: The forgot password token.
        :param request: Optional FastAPI request that
        triggered the operation, defaults to None.
        """
        pass

    async def on_after_reset_password(self, user: models.UP, request: Request | None=None) -> None:
        """
        Perform logic after successful password reset.

        *You should overload this method to add your own logic.*

        :param user: The user that reset its password.
        :param request: Optional FastAPI request that
        triggered the operation, defaults to None.
        """
        pass

    async def on_after_login(self, user: models.UP, request: Request | None=None, response: Response | None=None) -> None:
        """
        Perform logic after user login.

        *You should overload this method to add your own logic.*

        :param user: The user that is logging in
        :param request: Optional FastAPI request
        :param response: Optional response built by the transport.
        Defaults to None
        """
        pass

    async def on_before_delete(self, user: models.UP, request: Request | None=None) -> None:
        """
        Perform logic before user delete.

        *You should overload this method to add your own logic.*

        :param user: The user to be deleted
        :param request: Optional FastAPI request that
        triggered the operation, defaults to None.
        """
        pass

    async def on_after_delete(self, user: models.UP, request: Request | None=None) -> None:
        """
        Perform logic before user delete.

        *You should overload this method to add your own logic.*

        :param user: The user to be deleted
        :param request: Optional FastAPI request that
        triggered the operation, defaults to None.
        """
        pass

    async def authenticate(self, credentials: OAuth2PasswordRequestForm) -> models.UP | None:
        """
        Authenticate and return a user following an email and a password.

        Will automatically upgrade password hash if necessary.

        :param credentials: The user credentials.
        :return: The authenticated user of type models.UP if credentials are valid,
        otherwise None.
        """
        pass

    async def _update(self, user: models.UP, update_dict: dict[str, Any]) -> models.UP:
        pass

class UUIDIDMixin:
    """
    Mixin for parsing and validating Id of type UUID.
    """

    def parse_id(self, value: Any) -> uuid.UUID:
        pass

class IntegerIDMixin:
    """
    Mixin for parsing and validating Id of type Integer.
    """

    def parse_id(self, value: Any) -> int:
        pass
UserManagerDependency = DependencyCallable[BaseUserManager[models.UP, models.ID]]
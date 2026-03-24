import secrets
from typing import Protocol
from pwdlib import PasswordHash
from pwdlib.hashers.argon2 import Argon2Hasher
from pwdlib.hashers.bcrypt import BcryptHasher

class PasswordHelperProtocol(Protocol):

    def verify_and_update(self, plain_password: str, hashed_password: str) -> tuple[bool, str | None]:
        pass

    def hash(self, password: str) -> str:
        pass

    def generate(self) -> str:
        pass

class PasswordHelper(PasswordHelperProtocol):

    def __init__(self, password_hash: PasswordHash | None=None) -> None:
        if password_hash is None:
            self.password_hash = PasswordHash((Argon2Hasher(), BcryptHasher()))
        else:
            self.password_hash = password_hash

    def verify_and_update(self, plain_password: str, hashed_password: str) -> tuple[bool, str | None]:
        pass

    def hash(self, password: str) -> str:
        pass

    def generate(self) -> str:
        pass
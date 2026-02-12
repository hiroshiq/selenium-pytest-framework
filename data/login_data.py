from dataclasses import dataclass


@dataclass(frozen=True)
class UserCredential:
    username: str
    password: str


VALID_USER = UserCredential(
    username="standard_user",
    password="secret_sauce"
)

INVALID_USER = UserCredential(
    username="invalid_user",
    password="wrong_password"
)

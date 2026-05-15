import secrets


def new_activation_key() -> str:
    return secrets.token_urlsafe(24)


def new_connection_token() -> str:
    return secrets.token_urlsafe(24)

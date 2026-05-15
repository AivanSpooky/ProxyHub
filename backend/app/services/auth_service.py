from datetime import datetime, timedelta, timezone

from sqlalchemy.orm import Session

from app.core.config import settings
from app.core.exceptions import DomainError
from app.core.security import create_access_token, hash_password, verify_password
from app.models import User
from app.repositories import UserRepository
from app.services.key_generator import new_activation_key


class AuthService:
    def __init__(self, db: Session) -> None:
        self._db = db
        self._users = UserRepository(db)

    def register(self, email: str, password: str, password_confirm: str) -> User:
        if password != password_confirm:
            raise DomainError("Пароли не совпадают")
        if self._users.get_by_email(email):
            raise DomainError("Пользователь с таким email уже зарегистрирован")
        key = new_activation_key()
        expires = None
        if settings.activation_key_ttl_hours:
            expires = datetime.now(timezone.utc) + timedelta(hours=settings.activation_key_ttl_hours)
        user = User(
            email=email,
            password_hash=hash_password(password),
            is_active=True,
            activation_key=key,
            activation_key_expires=expires,
        )
        self._users.add(user)
        self._db.commit()
        self._db.refresh(user)
        from app.tasks.email_tasks import send_activation_email_task

        send_activation_email_task.delay(user.email, key)
        return user

    def login(self, email: str, password: str) -> str:
        user = self._users.get_by_email(email)
        if not user or not verify_password(password, user.password_hash):
            raise DomainError("Неверный email или пароль", status_code=401)
        if not user.is_active:
            raise DomainError("Учётная запись деактивирована", status_code=403)
        return create_access_token(user.id)

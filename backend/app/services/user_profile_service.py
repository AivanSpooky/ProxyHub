from datetime import datetime, timedelta, timezone

from sqlalchemy.orm import Session

from app.core.config import settings
from app.core.exceptions import DomainError
from app.core.security import hash_password, verify_password
from app.models import User
from app.repositories import UserRepository
from app.repositories.vm_repository import VmRepository
from app.services.key_generator import new_activation_key


class UserProfileService:
    def __init__(self, db: Session) -> None:
        self._db = db
        self._users = UserRepository(db)
        self._vms = VmRepository(db)

    def rotate_activation_key(self, user: User) -> None:
        self._vms.release_by_user(user.id)
        key = new_activation_key()
        expires = None
        if settings.activation_key_ttl_hours:
            expires = datetime.now(timezone.utc) + timedelta(hours=settings.activation_key_ttl_hours)
        user.activation_key = key
        user.activation_key_expires = expires
        self._db.commit()
        from app.tasks.email_tasks import send_activation_email_task

        send_activation_email_task.delay(user.email, key)

    def change_password(self, user: User, old_password: str, new_password: str) -> None:
        if not verify_password(old_password, user.password_hash):
            raise DomainError("Неверный текущий пароль", status_code=400)
        user.password_hash = hash_password(new_password)
        self._db.commit()

    def release_lease_for_user(self, user_id: int) -> None:
        user = self._users.get_by_id(user_id)
        if not user:
            return
        self._vms.release_by_user(user_id)
        self._db.commit()

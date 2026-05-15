from datetime import datetime, timezone

from sqlalchemy.orm import Session

from app.core.exceptions import InvalidActivationKeyError, NoFreeVmError
from app.repositories import UserRepository
from app.repositories.vm_repository import VmRepository


class ActivationService:
    def __init__(self, db: Session) -> None:
        self._db = db
        self._users = UserRepository(db)
        self._vms = VmRepository(db)

    def activate(self, activation_key: str) -> tuple[str, int, str, int]:
        user = self._users.get_by_activation_key(activation_key.strip())
        if user is None:
            raise InvalidActivationKeyError()
        now = datetime.now(timezone.utc)
        if user.activation_key_expires is not None and user.activation_key_expires < now:
            raise InvalidActivationKeyError("Ключ активации истёк")

        vm = self._vms.allocate_first_free(user.id)
        if vm is None:
            self._db.rollback()
            raise NoFreeVmError()

        user.activation_key = None
        self._db.commit()
        self._db.refresh(vm)
        return vm.host, vm.port, vm.protocol, user.id

from datetime import datetime, timezone

from sqlalchemy import select, update
from sqlalchemy.orm import Session

from app.models import VirtualMachine


class VmRepository:
    def __init__(self, session: Session) -> None:
        self._session = session

    def allocate_first_free(self, user_id: int) -> VirtualMachine | None:
        stmt = (
            select(VirtualMachine)
            .where(
                VirtualMachine.is_active.is_(True),
                VirtualMachine.current_user_id.is_(None),
            )
            .with_for_update(skip_locked=True)
            .limit(1)
        )
        vm = self._session.scalars(stmt).first()
        if vm is None:
            return None
        now = datetime.now(timezone.utc)
        vm.current_user_id = user_id
        vm.last_used_at = now
        self._session.flush()
        return vm

    def release_by_user(self, user_id: int) -> None:
        self._session.execute(
            update(VirtualMachine)
            .where(VirtualMachine.current_user_id == user_id)
            .values(current_user_id=None)
        )

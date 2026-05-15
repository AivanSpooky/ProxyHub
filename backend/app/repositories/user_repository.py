from sqlalchemy.orm import Session

from app.models import User


class UserRepository:
    def __init__(self, session: Session) -> None:
        self._session = session

    def get_by_id(self, user_id: int) -> User | None:
        return self._session.get(User, user_id)

    def get_by_email(self, email: str) -> User | None:
        return self._session.query(User).filter(User.email == email).first()

    def get_by_activation_key(self, key: str) -> User | None:
        return self._session.query(User).filter(User.activation_key == key).first()

    def add(self, user: User) -> User:
        self._session.add(user)
        self._session.flush()
        return user

    def refresh(self, user: User) -> None:
        self._session.refresh(user)

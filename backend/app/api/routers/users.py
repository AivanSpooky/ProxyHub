from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.api.deps import get_current_user
from app.db.session import get_db
from app.models import User
from app.schemas.user import ChangePasswordRequest, RotateKeyMessage, UserMeResponse
from app.services.user_profile_service import UserProfileService

router = APIRouter(prefix="/users", tags=["users"])


def _user_me(user: User) -> UserMeResponse:
    return UserMeResponse(
        id=user.id,
        email=user.email,
        is_active=user.is_active,
        activation_key=user.activation_key,
        activation_key_expires=user.activation_key_expires.isoformat() if user.activation_key_expires else None,
    )


@router.get("/me", response_model=UserMeResponse)
def me(current: User = Depends(get_current_user)) -> UserMeResponse:
    return _user_me(current)


@router.post("/me/rotate-key", response_model=RotateKeyMessage)
def rotate_key(current: User = Depends(get_current_user), db: Session = Depends(get_db)) -> RotateKeyMessage:
    UserProfileService(db).rotate_activation_key(current)
    return RotateKeyMessage(message="Новый ключ сгенерирован и отправлен на email")


@router.post("/me/change-password", status_code=status.HTTP_204_NO_CONTENT)
def change_password(
    body: ChangePasswordRequest,
    current: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> None:
    UserProfileService(db).change_password(current, body.old_password, body.new_password)

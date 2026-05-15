from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.schemas.activation import ActivateKeyRequest, ActivateKeyResponse
from app.services.activation_service import ActivationService

router = APIRouter(tags=["activation"])


@router.post("/activate-key", response_model=ActivateKeyResponse)
def activate_key(body: ActivateKeyRequest, db: Session = Depends(get_db)) -> ActivateKeyResponse:
    host, port, protocol, user_id = ActivationService(db).activate(body.activation_key)
    return ActivateKeyResponse(host=host, port=port, protocol=protocol, user_id=user_id)

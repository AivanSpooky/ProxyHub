from fastapi import APIRouter, WebSocket, WebSocketDisconnect

from app.db.session import SessionLocal
from app.services.user_profile_service import UserProfileService
from app.websocket.manager import manager

router = APIRouter(tags=["websocket"])


@router.websocket("/ws/connection-status/{user_id}")
async def connection_status(websocket: WebSocket, user_id: int) -> None:
    await manager.connect(user_id, websocket)
    await manager.send_json(
        user_id,
        {"status": "connected", "message": "Сессия активна, данные прокси получены"},
    )
    try:
        while True:
            await websocket.receive_text()
    except WebSocketDisconnect:
        pass
    finally:
        manager.disconnect(user_id)
        with SessionLocal() as db:
            UserProfileService(db).release_lease_for_user(user_id)

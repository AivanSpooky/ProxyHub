from fastapi import WebSocket


class ConnectionManager:
    def __init__(self) -> None:
        self._active: dict[int, WebSocket] = {}

    async def connect(self, user_id: int, websocket: WebSocket) -> None:
        await websocket.accept()
        self._active[user_id] = websocket

    def disconnect(self, user_id: int) -> None:
        self._active.pop(user_id, None)

    async def send_json(self, user_id: int, payload: dict) -> None:
        ws = self._active.get(user_id)
        if ws:
            await ws.send_json(payload)


manager = ConnectionManager()

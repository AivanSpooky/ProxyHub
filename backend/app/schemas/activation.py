from pydantic import BaseModel, Field


class ActivateKeyRequest(BaseModel):
    activation_key: str = Field(min_length=10)


class ActivateKeyResponse(BaseModel):
    host: str
    port: int
    protocol: str
    user_id: int


class WsStatusPayload(BaseModel):
    status: str
    message: str | None = None

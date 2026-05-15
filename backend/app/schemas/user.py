from pydantic import BaseModel, EmailStr, Field


class UserMeResponse(BaseModel):
    id: int
    email: EmailStr
    is_active: bool
    activation_key: str | None
    activation_key_expires: str | None

    model_config = {"from_attributes": False}


class ChangePasswordRequest(BaseModel):
    old_password: str
    new_password: str = Field(min_length=8)


class RotateKeyMessage(BaseModel):
    message: str

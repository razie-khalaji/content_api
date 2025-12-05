from pydantic import BaseModel



class UserSchema(BaseModel):
    user_name: str
    password: str
    email: str | None = None
    phone: str

    model_config = {"from_attributes": True}


class UserResponse(BaseModel):
    id: int
    user_name: str
    email: str | None
    phone: str

    model_config = {"from_attributes": True}
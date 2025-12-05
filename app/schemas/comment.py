from pydantic import BaseModel
from app.schemas.user import UserResponse


class CommentSchema(BaseModel):
    text: str
    user_id: int
    post_id: int

    model_config = {"from_attributes": True}

class CommentResponse(BaseModel):
    id: int
    text: str
    post_id: int
    user: UserResponse

    model_config = {"from_attributes": True}
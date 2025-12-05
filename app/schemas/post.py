from pydantic import BaseModel
from app.schemas.comment import CommentResponse


class PostSchema(BaseModel):
    title: str
    content: str

    model_config = {"from_attributes": True}

class PostResponse(BaseModel):
    id: int
    title: str
    content: str
    # comment: CommentResponse

    model_config = {"from_attributes": True}
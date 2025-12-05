from pydantic import BaseModel

class NotificationSchema(BaseModel):
    user_id: int
    message: str

    model_config = {"from_attributes": True}

class NotificationResponse(NotificationSchema):
    id: int

from sqlalchemy.ext.asyncio import AsyncSession
from app.schemas.notification import NotificationSchema
from app.models.notification import Notification
from app.repositories.notification_repository import NotificationRepository

class NotificationService:

    def __init__(self):
        self.repo = NotificationRepository()

    async def save_notification(self, user_id: int, message: str, db: AsyncSession):
        data = NotificationSchema(user_id=user_id, message=message)
        notif = Notification(**data.model_dump())
        return await self.repo.create(db, notif)

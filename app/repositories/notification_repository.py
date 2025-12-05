from app.repositories.base_repository import BaseRepository
from app.models.notification import Notification

class NotificationRepository(BaseRepository):
    def __init__(self):
        super().__init__(Notification)

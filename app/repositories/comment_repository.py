from app.repositories.base_repository import BaseRepository
from app.models.comment import Comment

class CommentRepository(BaseRepository):
    def __init__(self):
        super().__init__(Comment)

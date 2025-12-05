from app.repositories.base_repository import BaseRepository
from app.models.post import Post

class PostRepository(BaseRepository):
    def __init__(self):
        super().__init__(Post)


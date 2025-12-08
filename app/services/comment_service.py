from fastapi import HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from app.repositories.comment_repository import CommentRepository
from app.schemas.comment import CommentSchema
from app.models.comment import Comment
from app.rabbitmq.rabbitmq_service import publish_message
import json


class CommentService:

    def __init__(self):
        self.repo = CommentRepository()

    async def index(self, db: AsyncSession):
        return await self.repo.get_all(db)

    async def show(self, comment_id: int, db: AsyncSession):
        comment = await self.repo.get_by_id(db, comment_id)
        if not comment:
            raise HTTPException(404, "Comment not found")
        return comment

    async def create(self, data: CommentSchema, db: AsyncSession):
        comment = Comment(**data.dict())
        new_comment = await self.repo.create(db, comment)

        payload = {
            "type": "comment_created",
            "user_id": new_comment.user_id,
            "post_id": new_comment.post_id,
            "message": new_comment.text
        }

        await publish_message(json.dumps(payload))

        return new_comment

    async def update(self, comment_id: int, data: CommentSchema, db: AsyncSession):
        comment = await self.repo.get_by_id(db, comment_id)
        if not comment:
            raise HTTPException(404, "Comment not found")

        for key, value in data.dict().items():
            setattr(comment, key, value)

        await self.repo.update(db)
        return {"message": "Comment updated"}

    async def delete(self, comment_id: int, db: AsyncSession):
        comment = await self.repo.get_by_id(db, comment_id)
        if not comment:
            raise HTTPException(404, "Comment not found")

        await self.repo.delete(db, comment)
        return {"message": "Comment deleted"}

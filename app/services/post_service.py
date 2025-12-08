from fastapi import HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from app.repositories.post_repository import PostRepository
from app.schemas.post import PostSchema
from app.models.post import Post
from app.redis_service import redis_client
import json


class PostService:

    def __init__(self):
        self.repo = PostRepository()
        self.cache_key = "posts:list"

    async def index(self, db: AsyncSession):
        cached_data = await redis_client.get(self.cache_key)

        if cached_data:
            return json.loads(cached_data)

        posts = await self.repo.get_all(db)

        serialized = [post.as_dict() for post in posts]
        await redis_client.set(self.cache_key, json.dumps(serialized), ex=60)

        return posts

    async def show(self, post_id: int, db: AsyncSession):
        post = await self.repo.get_by_id(db, post_id)
        if not post:
            raise HTTPException(404, "Post not found")
        return post

    async def create(self, data: PostSchema, db: AsyncSession):
        post = Post(**data.dict())
        new_post = await self.repo.create(db, post)

        await redis_client.delete(self.cache_key)
        return new_post

    async def update(self, post_id: int, data: PostSchema, db: AsyncSession):
        post = await self.repo.get_by_id(db, post_id)
        if not post:
            raise HTTPException(404, "Post not found")

        for key, value in data.dict().items():
            setattr(post, key, value)

        await self.repo.update(db)

        await redis_client.delete(self.cache_key)
        return {"message": "Post updated"}

    async def delete(self, post_id: int, db: AsyncSession):
        post = await self.repo.get_by_id(db, post_id)
        if not post:
            raise HTTPException(404, "Post not found")

        await self.repo.delete(db, post)

        await redis_client.delete(self.cache_key)
        return {"message": "Post deleted"}

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select


class BaseRepository:

    def __init__(self, model):
        self.model = model

    async def get_all(self, db: AsyncSession):
        result = await db.execute(select(self.model))
        return result.scalars().all()

    async def get_by_id(self, db: AsyncSession, id: int):
        result = await db.execute(
            select(self.model).where(self.model.id == id)
        )
        return result.scalars().first()

    async def create(self, db: AsyncSession, obj):
        db.add(obj)
        await db.commit()
        await db.refresh(obj)
        return obj

    async def update(self, db: AsyncSession):
        await db.commit()

    async def delete(self, db: AsyncSession, obj):
        await db.delete(obj)
        await db.commit()

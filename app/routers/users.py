from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.services.user_service import UserService
from app.database import get_db
from app.schemas.user import UserSchema
from app.dependencies import get_current_user

router = APIRouter(
    prefix="/users",
    dependencies=[Depends(get_current_user)]
)

service = UserService()


@router.get("/")
async def index(db: AsyncSession = Depends(get_db)):
    return await service.index(db)


@router.get("/{id}")
async def show(id: int, db: AsyncSession = Depends(get_db)):
    return await service.show(id, db)


@router.put("/{id}")
async def update(id: int, data: UserSchema, db: AsyncSession = Depends(get_db)):
    return await service.update(id, data, db)


@router.delete("/{id}")
async def delete(id: int, db: AsyncSession = Depends(get_db)):
    return await service.delete(id, db)

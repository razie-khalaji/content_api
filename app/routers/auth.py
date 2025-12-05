from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.services.user_service import UserService
from app.schemas.user import UserSchema
from app.schemas.login import LoginSchema
from app.database import get_db

router = APIRouter(prefix="/auth")

service = UserService()


@router.post("/register")
async def register(data: UserSchema, db: AsyncSession = Depends(get_db)):
    return await service.register(data, db)


@router.post("/login")
async def login(data: LoginSchema, db: AsyncSession = Depends(get_db)):
    return await service.login(data, db)

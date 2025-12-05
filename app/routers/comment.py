from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.dependencies import get_current_user
from app.services.comment_service import CommentService
from app.schemas.comment import CommentSchema, CommentResponse
from app.database import get_db

router = APIRouter(
    prefix="/comments",
    dependencies=[Depends(get_current_user)]
)

service = CommentService()


@router.get("/", response_model=list[CommentResponse])
async def index(db: AsyncSession = Depends(get_db)):
    return await service.index(db)


@router.get("/{comment_id}", response_model=CommentResponse)
async def show(comment_id: int, db: AsyncSession = Depends(get_db)):
    return await service.show(comment_id, db)


@router.post("/", response_model=CommentResponse)
async def create(data: CommentSchema, db: AsyncSession = Depends(get_db)):
    return await service.create(data, db)


@router.put("/{comment_id}")
async def update(comment_id: int, data: CommentSchema, db: AsyncSession = Depends(get_db)):
    return await service.update(comment_id, data, db)


@router.delete("/{comment_id}")
async def delete(comment_id: int, db: AsyncSession = Depends(get_db)):
    return await service.delete(comment_id, db)

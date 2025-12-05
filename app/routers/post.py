from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.dependencies import get_current_user
from app.database import get_db
from app.services.post_service import PostService
from app.schemas.post import PostSchema, PostResponse

router = APIRouter(
    prefix="/posts",
    dependencies=[Depends(get_current_user)]
)

service = PostService()

@router.get("/", response_model=list[PostResponse])
async def index(db: AsyncSession = Depends(get_db)):
    return await service.index(db)

@router.get("/{post_id}", response_model=PostResponse)
async def show(post_id: int, db: AsyncSession = Depends(get_db)):
    return await service.show(post_id, db)

@router.post("/", response_model=PostResponse)
async def create(data: PostSchema, db: AsyncSession = Depends(get_db)):
    return await service.create(data, db)

@router.put("/{post_id}")
async def update(post_id: int, data: PostSchema, db: AsyncSession = Depends(get_db)):
    return await service.update(post_id, data, db)

@router.delete("/{post_id}")
async def delete(post_id: int, db: AsyncSession = Depends(get_db)):
    return await service.delete(post_id, db)

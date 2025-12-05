from fastapi import FastAPI
from app.database import Base, engine
from app.routers.comment import router as comments_router
from app.routers.post import router as post_router
from app.routers.users import router as users_router
from app.routers.auth import router as auth_router

import app.models.notification

async def init_models():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

app = FastAPI()

@app.on_event("startup")
async def on_startup():
    await init_models()

app.include_router(auth_router)
app.include_router(users_router)
app.include_router(post_router)
app.include_router(comments_router)

from fastapi import HTTPException
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.repositories.user_repository import UserRepository
from app.schemas.user import UserSchema
from app.schemas.login import LoginSchema
from app.models.user import User
from app.core.auth import create_access_token, hash_password, verify_password


class UserService:

    def __init__(self):
        self.repo = UserRepository()

    async def index(self, db: AsyncSession):
        return await self.repo.get_all(db)

    async def show(self, id: int, db: AsyncSession):
        user = await self.repo.get_by_id(db, id)
        if not user:
            raise HTTPException(404, "User not found")
        return user

    async def update(self, id: int, data: UserSchema, db: AsyncSession):
        user = await self.repo.get_by_id(db, id)
        if not user:
            raise HTTPException(404, "User not found")

        for key, value in data.dict().items():
            if key == "password":
                value = hash_password(value)
            setattr(user, key, value)

        await self.repo.update(db)
        return user

    async def delete(self, id: int, db: AsyncSession):
        user = await self.repo.get_by_id(db, id)
        if not user:
            raise HTTPException(404, "User not found")

        await self.repo.delete(db, user)
        return {"message": "User deleted"}

    async def register(self, data: UserSchema, db: AsyncSession):

        # check username
        result = await db.execute(
            select(User).where(User.user_name == data.user_name)
        )
        if result.scalar():
            raise HTTPException(400, "Username already exists")

        # check email
        if data.email:
            result = await db.execute(
                select(User).where(User.email == data.email)
            )
            if result.scalar():
                raise HTTPException(400, "Email already exists")

        # check phone
        result = await db.execute(
            select(User).where(User.phone == data.phone)
        )
        if result.scalar():
            raise HTTPException(400, "Phone already exists")

        hashed = hash_password(data.password)

        user = User(
            user_name=data.user_name,
            phone=data.phone,
            email=data.email,
            password=hashed,
        )

        return await self.repo.create(db, user)

    async def login(self, data: LoginSchema, db: AsyncSession):

        result = await db.execute(
            select(User).where(User.user_name == data.user_name)
        )
        user = result.scalar()

        if not user or not verify_password(data.password, user.password):
            raise HTTPException(401, "Invalid credentials")

        token = create_access_token({
            "sub": user.user_name,
            "id": user.id
        })

        return {"access_token": token, "token_type": "bearer"}

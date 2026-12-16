import asyncio
from sqlalchemy import select

from database import async_engine, AsyncSessionLocal, Base
from models.user import User, UserRole


async def init_db():

    async with async_engine.begin() as conn:

        await conn.run_sync(Base.metadata.create_all)


    async with AsyncSessionLocal() as session:

        result = await session.execute(select(User).where(User.login == "admin"))
        admin_exists = result.scalar_one_or_none()

        if not admin_exists:
            admin_user = User(
                login="admin",
                password="admin123",
                role=UserRole.admin,
                is_active=True
            )
            user = User(
                login="user",
                password='user123',
                role=UserRole.user,
                is_active=True
            )
            session.add(admin_user)
            session.add(user)
            await session.commit()
            print("✅ Администратор успешно создан (Логин: admin, Пароль: admin123)")
        else:
            print("ℹ️ Администратор уже существует.")


if __name__ == "__main__":
    asyncio.run(init_db())
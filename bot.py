from aiogram import Bot, Dispatcher
from config import TOKEN
from handlers import start, register, admin, doctor, user, stats

bot = Bot(token=TOKEN)
dp = Dispatcher()

dp.include_router(start.router)
dp.include_router(register.router)
dp.include_router(admin.router)
dp.include_router(doctor.router)
dp.include_router(user.router)
dp.include_router(stats.router)

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    import asyncio
    asyncio.run(main())

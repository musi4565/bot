from aiogram import Router
from aiogram.types import Message
from aiogram.filters import CommandStart

router = Router()


@router.message(CommandStart())
async def start(message: Message):
    await message.answer(
        "🏥 Klinikaga xush kelibsiz!\n\n"
        "/register — Qabulga yozilish\n"
        "/qabul — Mening qabullarim\n"
        "/admin — Admin panel\n"
        "/doctor — Doctor panel\n"
        "/status — Statistika (faqat admin)"
    )

from aiogram import Router
from aiogram.types import Message
from aiogram.filters import Command
from config import ADMINS
from db import connect_db
from datetime import date

router = Router()



@router.message(Command("status"))
async def admin_stats(message: Message):
    if message.from_user.id not in ADMINS:
        return

    db = await connect_db()
    total = await db.fetchval("SELECT COUNT(*) FROM soat")
    today = await db.fetchval("SELECT COUNT(*) FROM soat WHERE visit_date=$1", date.today())
    await db.close()

    await message.answer(f"📊 Statistika:\n📅 Bugun: {today}\n📦 Jami: {total}")

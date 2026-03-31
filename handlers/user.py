from aiogram import Router
from aiogram.types import Message
from aiogram.filters import Command
from db import connect_db

router = Router()


@router.message(Command("qabul"))
async def my_appointments(message: Message):
    db = await connect_db()
    rows = await db.fetch(
            "SELECT visit_date, visit_time, status, data.name FROM soat soat LEFT JOIN doctor data ON soat.doctor_id = data.id WHERE soat.user_id=$1",
            message.from_user.id
        )
    await db.close()

    if not rows:
        await message.answer("📭 Sizda qabul yo‘q")
        return

    for r in rows:
        status_text = {
            'pending': '⏳ Kutilmoqda',
            'ha': '✅ Tasdiqlandi',
            'yoq': '❌ Rad etildi'
        }.get(r['status'], r['status'])
        
        await message.answer(
            f"📅 {r['visit_date']} ⏰ {r['visit_time']}\n"
            f"👨‍⚕️ Doktor: {r['name'] or 'Nomalum'}\n"
            f"📌 Holat: {status_text}"
        )

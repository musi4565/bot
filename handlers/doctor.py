from aiogram import Router, F
from aiogram.types import Message, CallbackQuery, InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.filters import Command
from config import DOCTORS
from db import connect_db

router = Router()



@router.message(Command("doctor"))
async def doctor_panel(message: Message):
    if message.from_user.id not in DOCTORS:
        await message.answer("❌ Siz doctor emassiz")
        return

    db = await connect_db()
    doc_row = await db.fetchrow("SELECT id, name FROM doctor WHERE telegram_id=$1", message.from_user.id)
    if not doc_row:
        await message.answer("❌ Doktor ma'lumotlari topilmadi")
        return

    rows = await db.fetch(
            """
            SELECT soat.id, soat.user_id, users.name, users.surname, soat.visit_date, soat.visit_time, soat.problem
            FROM soat 
            JOIN users users ON soat.user_id = usera.telegram_id
            WHERE soat.status='pending' AND soat.doctor_id=$1
            ORDER BY soat.id DESC
            """,
            doc_row['id']
        )
    await db.close()

    if not rows:
        await message.answer("📭 Yangi qabul yo‘q")
        return

    for r in rows:
        kb = InlineKeyboardMarkup(inline_keyboard=[[ 
            InlineKeyboardButton(text="✅ Tasdiqlash", callback_data=f"doctor_xa_{r['id']}"),
            InlineKeyboardButton(text="❌ Rad etish", callback_data=f"doctor_yoq_{r['id']}")
        ]])
        text = (
            f"🆔 {r['id']}\n"
            f"👤 {r['user_id']} | {r['name']} {r['surname']}\n"
            f"📅 {r['visit_date']} ⏰ {r['visit_time']}\n"
            f"📝 {r['problem']}"
        )
        await message.answer(text, reply_markup=kb)

from aiogram import Router, F
from aiogram.types import Message, CallbackQuery, InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.filters import Command
from config import ADMINS, DOCTORS
from db import connect_db

router = Router()

@router.message(Command("admin"))
async def admin_panel(message: Message):
    if message.from_user.id not in ADMINS:
        await message.answer("❌ Siz admin emassiz")
        return

    db = await connect_db()
    try:
        rows = await db.fetch("""
            SELECT soat.id, soat.user_id, users.name, users.surname, users.age, users.phone, data.name AS doctor_name, 
            soat.visit_date, soat.visit_time, soat.problem, soat.status
            FROM soat 
            JOIN users users ON soat.user_id = users.telegram_id
            JOIN doctor data ON soat.doctor_id = data.id
            WHERE soat.status='pending'
        """)
    finally:
        await db.close()

    if not rows:
        await message.answer("📭 Tasdiqlanmagan qabul yo‘q")
        return

    for r in rows:
        kb = InlineKeyboardMarkup(inline_keyboard=[[ 
            InlineKeyboardButton(text="✅ Tasdiqlash", callback_data=f"admin_ha_{r['id']}"),
            InlineKeyboardButton(text="❌ Rad etish", callback_data=f"admin_yoq_{r['id']}"),
            InlineKeyboardButton(text="🗑 O‘chirish", callback_data=f"admin_ochirish_{r['id']}")
        ]])
        text = (
            f"🆔 {r['id']}\n"
            f"👤 {r['user_id']} | {r['name']} {r['surname']}\n"
            f"🎂 {r['age']}  ☎️ {r['phone']}\n"
            f"👨‍⚕️ {r['doctor_name']}\n"
            f"📅 {r['visit_date']} ⏰ {r['visit_time']}\n"
            f"📝 {r['problem']}\n"
            f"Status: {r['status']}"
        )
        await message.answer(text, reply_markup=kb)



@router.callback_query(F.data.startswith("admin_") | F.data.startswith("doctor_"))
async def handle_actions(call: CallbackQuery):
    parts = call.data.split("_", 2)
    if len(parts) != 3:
        await call.answer("❌ Noto'g'ri amal", show_alert=True)
        return
    role, action, id_str = parts
    try:
        appointment_id = int(id_str)
    except ValueError:
        await call.answer("❌ Noto'g'ri id", show_alert=True)
        return

    db = await connect_db()
    try:
        if role == "admin":
            if call.from_user.id not in ADMINS:
                await call.answer("❌ Admin emassiz", show_alert=True)
                return

            if action == "ha":
                await db.execute("UPDATE soat SET status='confirmed' WHERE id=$1", appointment_id)
                await call.message.edit_text(call.message.text + "\n✅ Tasdiqlandi")
            elif action == "yoq":
                await db.execute("UPDATE soat SET status='rejected' WHERE id=$1", appointment_id)
                await call.message.edit_text(call.message.text + "\n❌ Rad etildi")
            elif action == "ochirish":
                await db.execute("DELETE FROM soat WHERE id=$1", appointment_id)
                await call.message.edit_text(call.message.text + "\n🗑 O‘chirildi")

        elif role == "doctor":
            if call.from_user.id not in DOCTORS:
                await call.answer("❌ Siz doctor emassiz", show_alert=True)
                return

            if action == "ha":
                await db.execute("UPDATE soat SET status='confirmed' WHERE id=$1", appointment_id)
                await call.message.edit_text(call.message.text + "\n✅ Tasdiqlandi")
            elif action == "yoq":
                await db.execute("UPDATE soat SET status='rejected' WHERE id=$1", appointment_id)
                await call.message.edit_text(call.message.text + "\n❌ Rad etildi")
    finally:
        await db.close()

    await call.answer()

from aiogram import Router, F
from aiogram.types import Message, CallbackQuery, ReplyKeyboardRemove
from aiogram.fsm.context import FSMContext
from datetime import datetime, date, time

from states import RegisterState, EditState
from keyboards import phone_keyboard, edit_keyboard, edit_options_kb
from db import connect_db

router = Router()


@router.message(F.text == "/register")
async def user_register(message: Message, state: FSMContext):
    await message.answer("📝 Ismingizni kiriting:")
    await state.set_state(RegisterState.name)


@router.message(RegisterState.name)
async def get_name(message: Message, state: FSMContext):
    await state.update_data(name=message.text)
    await message.answer("Familyangizni kiriting:")
    await state.set_state(RegisterState.surname)


@router.message(RegisterState.surname)
async def get_surname(message: Message, state: FSMContext):
    await state.update_data(surname=message.text)
    await message.answer("Yoshingizni kiriting:")
    await state.set_state(RegisterState.age)


@router.message(RegisterState.age)
async def get_age(message: Message, state: FSMContext):
    text = message.text.strip()
    if not text.isdigit():
        await message.answer("❌ Yosh faqat raqam bo‘lishi kerak. Qayta kiriting:")
        return
    age = int(text)
    if age < 1 or age > 99:
        await message.answer(
            "❌ Bunday yosh mavjud emas.\nIltimos, yoshingizni qayta kiriting:"
        )
        return
    await state.update_data(age=age)
    await message.answer(
        "📞 Telefon raqamingizni yuboring:", reply_markup=phone_keyboard
    )
    await state.set_state(RegisterState.phone)


@router.message(RegisterState.phone)
async def get_phone(message: Message, state: FSMContext):
    if not message.contact:
        await message.answer("❌ Tugma orqali raqam yuboring", reply_markup=phone_keyboard)
        return
    await state.update_data(phone=message.contact.phone_number)
    await message.answer("Qanday kasallik yoki nimadan qiynalayotganingizni yozing:", reply_markup=ReplyKeyboardRemove())
    await state.set_state(RegisterState.problem)


@router.message(RegisterState.problem)
async def get_problem(message: Message, state: FSMContext):
    await state.update_data(problem=message.text)
    db = await connect_db()
    try:
        rows = await db.fetch("SELECT id, name FROM doctor ORDER BY id")
    finally:
        await db.close()

    from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
    kb_buttons = [[InlineKeyboardButton(text=f"👨‍⚕️ {r['name']}", callback_data=f"doc_{r['id']}")] for r in rows]
    doctor_kb = InlineKeyboardMarkup(inline_keyboard=kb_buttons)

    await message.answer("👨‍⚕️ Qaysi doktorga murojaat qilmoqchisiz?\nPastdagi ro‘yxatdan tanlang:", reply_markup=doctor_kb)
    await state.set_state(RegisterState.doctor)


@router.callback_query(RegisterState.doctor)
async def choose_doctor(call: CallbackQuery, state: FSMContext):
    try:
        _, id_str = call.data.split("_")
        doc_id = int(id_str)
    except Exception:
        await call.answer("❌ Noto'g'ri doctor tanlovi", show_alert=True)
        return

    db = await connect_db()
    try:
        row = await db.fetchrow("SELECT id, name FROM doctor WHERE id=$1", doc_id)
    finally:
        await db.close()

    if not row:
        await call.answer("❌ Doctor topilmadi", show_alert=True)
        return

    doctor = {"id": row["id"], "name": row["name"]}
    await state.update_data(doctor=doctor)
    await call.message.answer(
        f"👨‍⚕️ {doctor['name']}\n\n"
        "⏰ Qabulga kelish vaqtini yozing:\nMasalan: 10:00 yoki 15:30"
    )
    await state.set_state(RegisterState.visit_time)


@router.message(RegisterState.visit_time)
async def get_visit_time(message: Message, state: FSMContext):
    data = await state.get_data()
    visit_time = message.text.strip()
    db = await connect_db()
    await db.execute(
        """
        INSERT INTO users (telegram_id, name, surname, age, phone)
        VALUES ($1,$2,$3,$4,$5)
        ON CONFLICT (telegram_id) DO UPDATE SET
        name=$2, surname=$3, age=$4, phone=$5
        """,
        message.from_user.id,
        data["name"],
        data["surname"],
        data["age"],
        data["phone"]
    )

    await db.execute(
        """
        INSERT INTO soat (user_id, doctor_id, visit_date, visit_time, problem, status)
        VALUES ($1, $2, $3, $4, $5, 'pending')
        """,
        message.from_user.id,
        data["doctor"]["id"],
        datetime.utcnow().date(),
        visit_time,
        data["problem"]
    )
    await db.close()

    await message.answer(
        "✅ MedLine klinikasini tanlaganingizdan hursandmiz!\n\n"
        f"👤 {data['name']} {data['surname']}\n"
        f"🎂 {data['age']}\n"
        f"👨‍⚕️ Doktor: {data['doctor']['name']}\n"
        f"⏰ Vaqt: {visit_time}\n"
        f"🩺 Muammo: {data['problem']}",
        reply_markup=edit_keyboard
    )
    await state.clear()


@router.callback_query(F.data == "edit")
async def choose_edit(call: CallbackQuery, state: FSMContext):
    await call.message.answer("Qaysi ma’lumotni o‘zgartirmoqchisiz?", reply_markup=edit_options_kb)


@router.callback_query(F.data == "edit_name")
async def edit_name(call: CallbackQuery, state: FSMContext):
    await call.message.answer("Yangi ismingizni kiriting:")
    await state.set_state(EditState.name)


@router.message(EditState.name)
async def update_name(message: Message, state: FSMContext):
    db = await connect_db()
    await db.execute("UPDATE users SET name=$1 WHERE telegram_id=$2", message.text, message.from_user.id)
    await db.close()
    await message.answer("✅ Ismingiz yangilandi!")
    await state.clear()


@router.callback_query(F.data == "edit_surname")
async def edit_surname(call: CallbackQuery, state: FSMContext):
    await call.message.answer("Yangi familyangizni kiriting:")
    await state.set_state(EditState.surname)


@router.message(EditState.surname)
async def update_surname(message: Message, state: FSMContext):
    db = await connect_db()
    await db.execute("UPDATE users SET surname=$1 WHERE telegram_id=$2", message.text, message.from_user.id)
    await db.close()
    await message.answer("✅ familyangiz yangilandi!")
    await state.clear()


@router.callback_query(F.data == "edit_age")
async def edit_age(call: CallbackQuery, state: FSMContext):
    await call.message.answer("Yangi yoshingizni kiriting:")
    await state.set_state(EditState.age)


@router.message(EditState.age)
async def update_age(message: Message, state: FSMContext):
    db = await connect_db()
    await db.execute("UPDATE users SET age=$1 WHERE telegram_id=$2", message.text, message.from_user.id)
    await db.close()
    await message.answer("✅ yoshingiz yangilandi!")
    await state.clear()


@router.callback_query(F.data == "edit_phone")
async def edit_phone(call: CallbackQuery, state: FSMContext):
    await call.message.answer("Yangi raqamningizni kiriting:")
    await state.set_state(EditState.phone)


@router.message(EditState.phone)
async def update_phone(message: Message, state: FSMContext):
    db = await connect_db()
    await db.execute("UPDATE users SET phone=$1 WHERE telegram_id=$2", message.text, message.from_user.id)
    await db.close()
    await message.answer("✅ raqamingiz yangilandi!")
    await state.clear()


@router.callback_query(F.data == "edit_problem")
async def edit_problem(call: CallbackQuery, state: FSMContext):
    await call.message.answer("Yangi problema kiriting:")
    await state.set_state(EditState.problem)


@router.message(EditState.problem)
async def update_problem(message: Message, state: FSMContext):
    db = await connect_db()
    try:
        await db.execute(
            """
            UPDATE soat
            SET problem = $1
            FROM (
                SELECT id FROM soat WHERE user_id=$2 ORDER BY id DESC LIMIT 1
            ) AS sub
            WHERE soat.id = sub.id
            """,
            message.text,
            message.from_user.id
        )
    finally:
        await db.close()
    await message.answer("✅ problema yangilandi!")
    await state.clear()

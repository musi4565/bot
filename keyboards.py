from aiogram.types import (
    ReplyKeyboardMarkup,
    KeyboardButton,
    InlineKeyboardMarkup,
    InlineKeyboardButton
)

phone_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="📞 Raqamni yuborish", request_contact=True)]
    ],
    resize_keyboard=True
)

doctor_kb = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text="👨‍⚕️ Terapevt", callback_data="doc_terapevt")],
        [InlineKeyboardButton(text="👁️ Ko'z dohtiri", callback_data="doc_eye")],
        [InlineKeyboardButton(text="❤️ Kardiolog", callback_data="doc_cardio")],
        [InlineKeyboardButton(text="🧠 Nevropatolog", callback_data="doc_neuro")],
        [InlineKeyboardButton(text="🦷 Stomatolog", callback_data="doc_dental")],
        [InlineKeyboardButton(text="👂 LOR", callback_data="doc_lor")],
        [InlineKeyboardButton(text="🦴 Travmatolog", callback_data="doc_trauma")],
        [InlineKeyboardButton(text="🔪 Jarroh", callback_data="doc_surgeon")],
        [InlineKeyboardButton(text="🍽️ Gastroenterolog", callback_data="doc_gastro")],
        [InlineKeyboardButton(text="👩‍⚕️ Ginekolog", callback_data="doc_gyno")],
        [InlineKeyboardButton(text="🧬 Endokrinolog", callback_data="doc_endo")],
        [InlineKeyboardButton(text="👶 Pediatr", callback_data="doc_pedia")],
        [InlineKeyboardButton(text="🩺 Urolog", callback_data="doc_urolog")]
    ]
)

doc = {
    "doc_terapevt": {"id": 1, "name": "Terapevt", "info": "Umumiy kasalliklar va boshlang'ich tekshiruv."},
    "doc_eye": {"id": 2, "name": "Ko'z dohtiri", "info": "Ko'rish muammolari va ko'z kasalliklari."},
    "doc_cardio": {"id": 3, "name": "Kardiolog", "info": "Yurak va qon bosimi muammolari."},
    "doc_neuro": {"id": 4, "name": "Nevropatolog", "info": "Asab va bosh og'rig'i."},
    "doc_dental": {"id": 5, "name": "Stomatolog", "info": "Tish va milk kasalliklari."},
    "doc_lor": {"id": 6, "name": "LOR", "info": "Quloq, burun, tomoq."},
    "doc_trauma": {"id": 7, "name": "Travmatolog", "info": "Suyak va jarohatlar."},
    "doc_surgeon": {"id": 8, "name": "Jarroh", "info": "Operatsiya talab qiladigan kasalliklar."},
    "doc_gastro": {"id": 9, "name": "Gastroenterolog", "info": "Oshqozon va ichak muammolari."},
    "doc_gyno": {"id": 10, "name": "Ginekolog", "info": "Ayollar salomatligi."},
    "doc_endo": {"id": 11, "name": "Endokrinolog", "info": "Gormonal kasalliklar."},
    "doc_pedia": {"id": 12, "name": "Pediatr", "info": "Bolalar kasalliklari."},
    "doc_urolog": {"id": 13, "name": "Urolog", "info": "Siydik yo'llari va erkaklar kasalliklari."}
}

edit_keyboard = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text="✏️ O‘zgartirish", callback_data="edit")]
    ]
)

edit_options_kb = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text="👤 Ism", callback_data="edit_name")],
        [InlineKeyboardButton(text="👥 Familiya", callback_data="edit_surname")],
        [InlineKeyboardButton(text="🎂 Yosh", callback_data="edit_age")],
        [InlineKeyboardButton(text="📞 Telefon", callback_data="edit_phone")],
        [InlineKeyboardButton(text="🩺 Muammo", callback_data="edit_problem")],
        [InlineKeyboardButton(text="⏰ Qabul vaqti", callback_data="edit_visit_time")]
    ]
)

admin_kb = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(text="✅", callback_data="confirm"),
            InlineKeyboardButton(text="❌", callback_data="reject"),
            InlineKeyboardButton(text="🗑", callback_data="delete")
        ]
    ]
)


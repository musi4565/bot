from aiogram.fsm.state import StatesGroup, State

# ===================== REGISTER =====================
class RegisterState(StatesGroup):
    name = State()
    surname = State()
    age = State()
    phone = State()
    problem = State()
    doctor = State()
    visit_date = State()
    visit_time = State()


# ===================== EDIT =====================
class EditState(StatesGroup):
    name = State()
    surname = State()
    age = State()
    phone = State()
    problem = State()
    doctor = State()
    visit_time = State()

from aiogram.fsm.state import StatesGroup, State



class FromState(StatesGroup):
    full_name = State()
    phone = State()
    email = State()
    pasport =  State()
    birthday = State()
    address = State()

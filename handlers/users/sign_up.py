from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message
from aiogram.fsm.context import FSMContext

from states.regiter import FromState

register_router = Router()

@register_router.message(Command("register"))
async def register_start(message: Message, state: FSMContext):
    await message.answer("Iltimos, familiyangizni kiriting.")
    await state.set_state(FromState.full_name)

@register_router.message(FromState.full_name)
async def get_fullname(message: Message, state: FSMContext):
    full_name = message.text
    await state.update_data(full_name=full_name)  # save to state
    await message.answer("Iltimos, telefon raqamingizni yozing.")
    await state.set_state(FromState.phone)

@register_router.message(FromState.phone)
async def get_phone_number(message: Message, state: FSMContext):
    phone = message.text
    await state.update_data(phone=phone)  # save to state
    await message.answer("emaillingizni kiriting:")
    await state.set_state(FromState.email)

@register_router.message(FromState.email)
async def get_email(message: Message, state: FSMContext):
    email = message.text
    await state.update_data(email=email)  # save to state
    await message.answer("Pasportingiz seriyasini kiriting ")
    await state.set_state(FromState.pasport)


@register_router.message(FromState.pasport)
async def get_pasport(message: Message, state: FSMContext):
    pasport = message.text
    await state.update_data(pasport=pasport)
    await message.answer("Tug'ilgan kuningizni kiriting (dd.mm.yy): ")
    await state.set_state(FromState.birthday)

@register_router.message(FromState.birthday)
async def get_birthday(message: Message, state: FSMContext):
    birthday = message.text
    await state.update_data(birthday=birthday)  # save to state
    await message.answer("Manzilingizni kiriting (Viloyat, tuman, ko'cha):")
    await state.set_state(FromState.address)

@register_router.message(FromState.address)
async def get_address(message: Message, state: FSMContext):
    address = message.text
    await state.update_data(address=address)  # save to state
    data = await state.get_data()
    await message.answer(f"Ma'lumotlar saqlandi:\nFamiliya: {data['full_name']}\nTelefon: {data['phone']}\n email : {data['email']}\nPaspir seriya: {data['pasport']}\nTug'ilgan kun: {data['birthday']}\nManzil: {data['address']}")
    await state.clear()





from aiogram import F,Router
from aiogram.types import Message
filters_router=Router()

@filters_router.message(F.contact | F.location)
async def handle_contact(message: Message):
    if message.location:
        lat, long = message.location.lotitude, message.location.longitude
        await message.answer(f"lat: {lat}; long: P{long}")
    else:
        await message.answer(f"Contact: {message.contact.phon_namber}")
    await message.answer("Qabul qilindi rahmat")
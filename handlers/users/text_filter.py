from aiogram import F, Router
from aiogram.types import Message, CallbackQuery

from keyboards.inline.button import inline_keyboard, url_keyboard
from utils.statics.answers import QUESTIONS,TELEGRAPH_LINK,ANSWER_1,ANSWER_2,ANSWER_3,ANSWER_4,ANSWER_5
from utils.statics.keyboards import FAQ,Manzil,Kurslar,MY_CONTACT,MY_LOCATION,Biz_haqimizda

text_router = Router()


@text_router.message(F.text == "📲 Tlifon_raqam")
async def send_contact(message: Message):
    PHONE_NUMBER = "+998997892901"
    await message.answer_contact(phone_number=PHONE_NUMBER, first_name="Admin", last_name="Jaloliddin")


@text_router.message(F.text == "🔍 Manzil")
async def location(message: Message):
    LATITUDE = 41.40926610
    LONGITUDE = 69.30800970
    await message.answer_location(latitude=LATITUDE, longitude=LONGITUDE)
    await message.answer("Ziyo o'quv markazi manzili.")


@text_router.message(F.text == "💁🏻 Biz_haqimizda")
async def about_us(message: Message):
    biz = "AgACAgIAAxkBAVpEz2eCacl9OY9JP_IJncAOvfcDquZwAAId5jEbwwoQSPrHRznhO61OAQADAgADcwADNgQ"
    await message.answer_photo(photo=biz, caption="Biz Ziyo o'quv markazida IT sohasini o'rgatamiz.")


@text_router.message(F.text == "🏫 Kurslar")
async def send_curse_data(message: Message):
    file_id = "AgACAgIAAxkBAVpLUWeCieqR-Gm5EDt8ptwoAlESow-JAAKk6zEbbeEZSCZ3SolLE4g8AQADAgADcwADNgQ"
    await message.answer_photo(photo=file_id, caption="Ziyo shool kurslari!", reply_markup=url_keyboard)


@text_router.message(F.text == FAQ)
async def send_faq(message: Message):
    await message.answer(text=QUESTIONS, reply_markup=inline_keyboard)
    await message.answer(text=TELEGRAPH_LINK)

@text_router.message(F.text.startswith("/quiz"))
async def send_answer_one(message: Message):
    command = message.text
    if command == "/quiz_1":
        await message.answer(text=ANSWER_1)
    elif command == "/quiz_2":
        await message.answer(text=ANSWER_2)
    elif command == "/quiz_3":
        await message.answer(text=ANSWER_3)
    elif command == "/quiz_4":
        await message.answer(text=ANSWER_4)
    elif command == "/quiz_5":
        await message.answer(text=ANSWER_5)
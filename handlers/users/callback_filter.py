from aiogram import F, Router
from utils.statics import answers
from aiogram.types import CallbackQuery

collback_router = Router()

@collback_router.callback_query(F.data.startswith("q"))
async def handle_inline_button(call: CallbackQuery):
    command = call.data
    if command == "qone":
        await call.message.answer(text=answers.ANSWER_1)
    elif command == "qtwo":
        await call.message.answer(text=answers.ANSWER_2)
    elif command == "qthee":
        await call.message.answer(text=answers.ANSWER_3)
    elif command == "qfour":
        await call.message.answer(text=answers.ANSWER_4)
    elif command == "qfive":
        await call.message.answer(text=answers.ANSWER_5)
    else:
        await call.message.repley("Mavjud bolmagan kamanda!")



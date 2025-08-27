from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

from utils.statics.keyboards import Manzil, Kurslar, Biz_haqimizda, Tlifon_raqam, MY_CONTACT, MY_LOCATION, FAQ

default_keyboard = ReplyKeyboardMarkup(resize_keyboard=True,
                               input_field_placeholder="Tugmadan foydalaning...",
                               keyboard=[
                    [

                      KeyboardButton(text=Manzil),
                      KeyboardButton(text=Kurslar),
                    ],

                    [
                      KeyboardButton(text=Biz_haqimizda),
                      KeyboardButton(text=Tlifon_raqam),
                    ],

                    [
                      KeyboardButton(text=MY_CONTACT, request_contact=True),
                      KeyboardButton(text=MY_LOCATION, request_location=True),
                    ],

                    [
                      KeyboardButton(text=FAQ),
                    ]

                    ])



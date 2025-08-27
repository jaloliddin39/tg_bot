from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

inline_keyboard = InlineKeyboardMarkup(inline_keyboard=[
    [
        InlineKeyboardButton(text="? quiz 1", callback_data="qone"),
    ],
    [
        InlineKeyboardButton(text="? quiz 2", callback_data="qtwo"),
        InlineKeyboardButton(text="? quiz 3", callback_data="qthree"),
    ],
    [
        InlineKeyboardButton(text="? quiz 4", callback_data="qfour"),
        InlineKeyboardButton(text="? quiz 5", callback_data="qfive"),
    ],
])

url_keyboard = InlineKeyboardMarkup(inline_keyboard=[
    [
        InlineKeyboardButton(text="Telegram", url="https://t.me/@ziyo_school"),
        InlineKeyboardButton(text="Instagram", url="https://instagram.com/@ziyo_school"),
        InlineKeyboardButton(text="Instant View", url="https://instagram.com/@ziyo_school"),
    ]
])

from aiogram.types import ReplyKeyboardMarkup, KeyboardButton


start_button = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text='Telefon raqamni yuborish', request_contact=True)
        ],
        [
            KeyboardButton(text='Lokatsiyani yuborish', request_location=True),
            KeyboardButton(text='Adminga murojaat')
        ],
        [
            KeyboardButton(text='/ariza'),
            KeyboardButton(text='/stop'),
            KeyboardButton(text='/help'),
            KeyboardButton(text='Userga murojaat')
        ]
    ],
    resize_keyboard=True,
    # is_persistent=True,
    # one_time_keyboard=True,
    input_field_placeholder='Tugmalarni birini bosing!'
)


admin_murojaat_tasdiq = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="HA"),
            KeyboardButton(text="YO'Q")
        ]
    ],
    resize_keyboard=True,
    input_field_placeholder='Adminga matnnigizni yuborishni tasdiqlang!!!',
    one_time_keyboard=True

)
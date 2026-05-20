from aiogram.types import (ReplyKeyboardMarkup, KeyboardButton,
                           InlineKeyboardMarkup, InlineKeyboardButton, ReplyKeyboardRemove)
from booking import booked_slots
from booking import beard_booked_slots


admin_kb = InlineKeyboardMarkup(
    inline_keyboard=[[InlineKeyboardButton(text="📋 All bookings",callback_data="all_bookings")]])

main = ReplyKeyboardMarkup(keyboard=[[KeyboardButton(text="Price for services")],
                                     [KeyboardButton(text="Support"),
                                      KeyboardButton(text="Contacts")]],
                            resize_keyboard=True,
                            input_field_placeholder="Choose what interests you...")

haircut_kb = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="Make an appointment", callback_data="book")]])

beards_kb = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="Make an appointment", callback_data="book1")]])

price = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="Haircuts", callback_data="Haircut")],
    [InlineKeyboardButton(text="Beards", callback_data="beards")]])

supports = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="Contact the operator", url="https://t.me/Dispectaz")]])

contact = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="Administrator", url="https://t.me/Dispectaz")]])

get_number = ReplyKeyboardMarkup(keyboard=[[KeyboardButton(text="Get number",
                                                           request_contact=True)]],
                                 resize_keyboard=True)

def time_keyboard(date: str):
    all_times = ["10:00", "12:00", "14:00", "16:00"]
    booked = booked_slots.get(date, [])
    keyboard = []
    for t in all_times:
        if t not in booked:
            keyboard.append([
                InlineKeyboardButton(text=t, callback_data=f"time_{t}")
            ])

    return InlineKeyboardMarkup(inline_keyboard=keyboard)

def beard_time_keyboard(date: str):

    all_times = ["10:00", "12:00", "14:00", "16:00"]

    booked = beard_booked_slots.get(date, [])

    keyboard = []

    for t in all_times:
        if t not in booked:
            keyboard.append([
                InlineKeyboardButton(
                    text=t,
                    callback_data=f"beard_time_{t}"
                )
            ])

    return InlineKeyboardMarkup(
        inline_keyboard=keyboard
    )


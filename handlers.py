from aiogram import F, Router
from aiogram.types import Message, CallbackQuery
from aiogram.filters import CommandStart, Command
from filters import IsRegistered
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram_calendar import SimpleCalendar, SimpleCalendarCallback

from filters import registered_users

from booking import bookings
from booking import current_service
from booking import beard_user_data
from booking import booked_slots
from booking import user_data

from keyboards import admin_kb
from keyboards import beard_time_keyboard
from keyboards import beards_kb
from keyboards import time_keyboard
from aiogram.types import ReplyKeyboardRemove
from keyboards import haircut_kb
import keyboards as kb

from dotenv import load_dotenv
import os

load_dotenv()

router = Router()

ADMIN_ID = os.getenv("ADMIN_ID")
if not ADMIN_ID:
    raise ValueError("ADMIN_ID not found")
ADMIN_ID = int(ADMIN_ID)

class Register(StatesGroup):
    name = State()
    number = State()

@router.message(Command("start"), IsRegistered())
async def cmd_start(message: Message):
    await message.answer("Welcome to our recording bot!"
                         "\nChoose the service you want to sign up for!", reply_markup=kb.main)

@router.message(F.text == "Price for services")
async def price(message: Message):
    await message.answer("Choose a service", reply_markup=kb.price)

@router.message(F.text == "Support")
async def supports(message: Message):
    await message.answer("Click the button below to contact support", reply_markup=kb.supports)

@router.message(F.text == "Contacts")
async def contact(message: Message):
    await message.answer("Click the button below to contact administration", reply_markup=kb.contact)

@router.callback_query(F.data == "Haircut")
async def haircut(callback: CallbackQuery):

    await callback.answer("Haircut")

    await callback.message.answer(
        "Men's haircut - from 30$\n"
        "Children's haircut - from 20$\n"
        "Haircut under the nozzle - from 10$\n"
        "Head camouflage - from 10$\n"
        "Styling - from 10$\n"
        "Haircut by an intern - from 10$",
        reply_markup=haircut_kb
    )

@router.callback_query(F.data == "book")
async def start_booking(callback: CallbackQuery):
    await callback.answer()
    user_data[callback.from_user.id] = {
        "service": "Haircut"
    }

    await callback.message.answer(
        "Choose a date:",
        reply_markup=await SimpleCalendar().start_calendar()
    )

@router.callback_query(SimpleCalendarCallback.filter())
async def process_date(callback: CallbackQuery, callback_data: dict):

    selected, date = await SimpleCalendar().process_selection(
        callback,
        callback_data
    )

    if selected:
        user_id = callback.from_user.id
        clean_date = str(date).split(" ")[0]
        user_data[user_id]["date"] = clean_date

        await callback.message.answer(
            "Choose time:",
            reply_markup=time_keyboard(clean_date)
        )


@router.callback_query(F.data.startswith("time_"))
async def choose_time(callback: CallbackQuery):

    time = callback.data.split("_")[1]

    user_id = callback.from_user.id

    date = user_data.get(user_id, {}).get("date")

    service = user_data.get(user_id, {}).get("service")

    if not date:
        await callback.message.answer("Select date first")
        return

    if date not in booked_slots:
        booked_slots[date] = []

    if time in booked_slots[date]:
        await callback.message.answer("Time already booked")
        return

    booked_slots[date].append(time)

    await callback.message.answer(
        f"Booked!\n\n"
        f"Service: {service}\n"
        f"Date: {date}\n"
        f"Time: {time}"
    )
    booking_data = {
        "name": callback.from_user.full_name,
        "username": callback.from_user.username or "None",
        "phone": "None",
        "service": service,
        "date": date,
        "time": time
    }

    bookings.append(booking_data)

    await callback.bot.send_message(
        ADMIN_ID,

        f"📥 NEW BOOKING\n\n"
        f"👤 User ID: {user_id}\n"
        f"💈 Service: {service}\n"
        f"📅 Date: {date}\n"
        f"⏰ Time: {time}"
    )

@router.message(Command("admin"))
async def admin_panel(message: Message):
    if message.from_user.id != ADMIN_ID:
        await message.answer("❌ You are not admin")
        return

    await message.answer(
        "⚙️ Admin panel",
        reply_markup=admin_kb
    )

@router.callback_query(F.data == "beards")
async def beards(callback: CallbackQuery):
    await callback.answer("Beards")
    await callback.message.answer(
        "Men's beards - from 15$\n"
        "Royal beard shaving - from 20$\n"
        "Mustache trimming - from 8$\n"
        "Beard camouflage - from 13$",
        reply_markup=beards_kb
    )


@router.callback_query(F.data == "book1")
async def start_beard_booking(callback: CallbackQuery):
    await callback.answer()
    user_data[callback.from_user.id] = {
        "service": "Beard"
    }
    await callback.message.answer(
        "Choose a date:",
        reply_markup=await SimpleCalendar().start_calendar()
    )

@router.callback_query(F.data.startswith("beard_time_"))
async def choose_beard_time(callback: CallbackQuery):

    time = callback.data.split("_")[2]

    user_id = callback.from_user.id

    date = user_data.get(user_id, {}).get("date")
    service = user_data.get(user_id, {}).get("service")

    if not date:
        await callback.message.answer("Select date first")
        return

    if date not in booked_slots:
        booked_slots[date] = []

    if time in booked_slots[date]:
        await callback.message.answer("Time already booked")
        return

    booked_slots[date].append(time)

    await callback.message.answer(
        f"Booked!\n\n"
        f"Service: {service}\n"
        f"Date: {date}\n"
        f"Time: {time}"
    )
    booking_data = {
        "name": callback.from_user.full_name,
        "username": callback.from_user.username or "None",
        "phone": "None",
        "service": service,
        "date": date,
        "time": time
    }

    bookings.append(booking_data)
    await callback.bot.send_message(
        ADMIN_ID,
        f"📥 NEW BOOKING\n\n"
        f"👤 User ID: {user_id}\n"
        f"💈 Service: {service}\n"
        f"📅 Date: {date}\n"
        f"⏰ Time: {time}"
    )

@router.callback_query(F.data == "signup")
async def singup(callback: CallbackQuery):
    await callback.answer("Signup")

@router.message(Command("register"))
async def register(message: Message, state: FSMContext):
    await state.set_state(Register.name)
    await message.answer("Please write your name")

@router.message(Register.name)
async def register_name(message: Message, state: FSMContext):
    await state.update_data(name=message.text)
    await state.set_state(Register.number)
    await message.answer("Please sand your number", reply_markup=kb.get_number)

@router.message(Register.number, F.contact)
async def register_number(message: Message, state: FSMContext):
    await state.update_data(number=message.contact.phone_number)
    data = await state.get_data()
    registered_users.append(message.from_user.id)
    await message.answer(
        f"Your name: {data['name']}\n"
        f"Number: {data['number']}\n"
        f"Now you can use: /start",
        reply_markup=ReplyKeyboardRemove()
    )

    await state.clear()

@router.message(Command("menu"), IsRegistered())
async def menu(message: Message):
    await message.answer("Меню")

@router.message()
async def not_registered(message: Message):
    if message.from_user.id not in registered_users:
        await message.answer(
            "Please first, register: /register"
        )

@router.message(F.text == "/admin")
async def admin_panel(message: Message):

    if message.from_user.id != ADMIN_ID:
        await message.answer("⛔ Access denied")
        return

    await message.answer(
        "Admin panel",
        reply_markup=admin_kb
    )

@router.callback_query(F.data == "all_bookings")
async def show_bookings(callback: CallbackQuery):

    if not bookings:
        await callback.message.answer("No bookings")
        return

    text = "📋 All bookings:\n\n"

    for book in bookings:

        name = book.get("name", "Unknown")
        username = book.get("username", "None")
        phone = book.get("phone", "None")
        service = book.get("service", "None")
        date = book.get("date", "None")
        time = book.get("time", "None")

        if username != "None":
            username = f"@{username}"

        text += (
            f"👤 Name: {name}\n"
            f"🔗 Username: {username}\n"
            f"📱 Phone: {phone}\n"
            f"💇 Service: {service}\n"
            f"📅 Date: {date}\n"
            f"⏰ Time: {time}\n\n"
        )

    await callback.message.answer(text)
    await callback.answer()
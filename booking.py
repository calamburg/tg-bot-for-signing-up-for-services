from aiogram import Router, F
from aiogram.types import CallbackQuery, InlineKeyboardMarkup, InlineKeyboardButton
from aiogram_calendar import SimpleCalendar, SimpleCalendarCallback

router = Router()

bookings = []

booked_slots = {}

user_data = {}

beard_user_data = {}

beard_booked_slots = {}

current_service = {}
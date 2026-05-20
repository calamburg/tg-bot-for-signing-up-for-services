from aiogram.filters import BaseFilter
from aiogram.types import Message


registered_users = []

class IsRegistered(BaseFilter):

    async def __call__(self, message: Message):

        return message.from_user.id in registered_users
# middlewares/auth.py - Auth middleware
from typing import Callable, Dict, Any, Awaitable
from aiogram import BaseMiddleware
from aiogram.types import Message, CallbackQuery

class AuthMiddleware(BaseMiddleware):
    def __init__(self, db):
        self.db = db

    async def __call__(
        self,
        handler: Callable[[Message, Dict[str, Any]], Awaitable[Any]],
        event: Message | CallbackQuery,
        data: Dict[str, Any]
    ) -> Any:
        # Добавляем объект БД в данные
        data['db'] = self.db
        
        # Получаем пользователя
        user_id = event.from_user.id
        player = await self.db.get_player_by_telegram_id(user_id)
        data['player'] = player
        
        return await handler(event, data)
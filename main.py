# main.py - Основной файл бота TonCity Survivor
import asyncio
import logging
from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.filters import CommandStart
from aiogram.types import Message, InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.fsm.storage.memory import MemoryStorage

from database import Database
from config import BOT_TOKEN, DB_PASSWORD

# Логирование
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Инициализация бота и диспетчераbot = Bot(token=BOT_TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
dp = Dispatcher(storage=MemoryStorage())

# Инициализация базы данных
db = Database(DB_PASSWORD)

# Главное меню игры
def get_main_menu() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="👤 Персонаж", callback_data="character")],
        [InlineKeyboardButton(text="🏃 Вылазка", callback_data="exploration")],
        [InlineKeyboardButton(text="🛠🏽 Крафт", callback_data="crafting")],
        [InlineKeyboardButton(text="📦 Инвентарь", callback_data="inventory")],
        [InlineKeyboardButton(text="📊 Статистика", callback_data="stats")]
    ])

@dp.message(CommandStart())
async def command_start_handler(message: Message) -> None:
    """Обработчик команды /start"""
    user_id = message.from_user.id
    username = message.from_user.username
    
    # Проверяем, есть ли игрок в БД
    player = await db.get_player_by_telegram_id(user_id)
    
    if not player:
        # Создаем нового игрока
        await db.create_player(user_id, username)
        await message.answer(
            "🌦 <b>Добро пожаловать в TonCity Survivor!</b>\n\n"
            "Мир изменился. Города лежат в руинах, и только немногие "
            "выжившие знают о существовании последнего убежища — TonCity.\n\n"
            "Создайте своего персонажа, чтобы начать выживание:"
        )
    else:
        # Существующий игрок
        characters = await db.get_player_characters(player['id'])
        if not characters:
            await message.answer(
                "У вас нет персонажа. Создайте нового:"
            )
        else:
            char = characters[0]  # БерБм первого персонажа
            await message.answer(
                f"🎮 <b>Гобро пожаловать обратно, {char['name']}!</b>\n\n"
                f"💪 Уровень: {char['level']}\n"
                f"❤ здоровье: {char['health']}/{char['max_health']}\n"
                f"⚡ Энергия: {char['energy']}/{char['max_energy']}\n",
                reply_markup=get_main_menu()
            )

async def main() -> None:
    """Запуск бота"""
    # Инициализация базы данных
    await db.init()
    
    # Запуск бота
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
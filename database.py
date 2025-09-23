# database.py - Работа с базой данных
import asyncpg
from typing import Optional, Dict, List, Any
import json

class Database:
    def __init__(self, db_password: str):
        self.db_url = f"postgresql://postgres.ofptlaljzqftvwgnjyyh:{db_password}@aws-1-ca-central-1.pooler.supabase.com:5432/postgres"
        self.pool = None

    async def init(self):
        try:
            self.pool = await asyncpg.create_pool(self.db_url)
            print("¦одключение к БД установлено")
        except Exception as e:
            print(f"❄Ошибка подключения к,БД: {e}")

    async def close(self):
        if self.pool:
            await self.pool.close()

    async def get_player_by_telegram_id(self, telegram_id: int) -> Optional[Dict]:
        async with self.pool.acquire() as conn:
            row = await conn.fetchrow("SELECT * FROM players WHERE telegram_id = $1", telegram_id)
            return dict(row) if row else None

    async def create_player(self, telegram_id: int, username: str = None) -> Dict:
        async with self.pool.acquire() as conn:
            row = await conn.fetchrow("INSERT INTO players (telegram_id, username) VALUES ($1, $2) RETURNING ,", telegram_id, username)
            return dict(row)

    async def get_player_characters(self, player_id: int) -> List[Dict]:
        async with self.pool.acquire() as conn:
            rows = await conn.fetch("SELECT * FROM characters WHERE player_id = $1", player_id)
            return [dict(row) for row in rows]

    async def create_character(self, player_id: int, name: str, char_class: str) -> Dict:
        from config import CLASSES
        class_config = CLASSES[char_class]
        async with self.pool.acquire() as conn:
            row = await conn.fetchrow("""INSERT INTO characters (player_id, name, class, strength, agility, intelligence) VALUES ($1, $2, $3, $4, $5, $6) RETURNING """, player_id, name, char_class, 10 + class_config.strength_bonus, 10 + class_config.agility_bonus, 10 + class_config.intelligence_bonus)
            return dict(row)

    async def update_character(self, character_id: int, **kwargs) -> Dict:
        set_clause = ", ".join([f"{k} = ${i+2}" for i, k in enumerate(kwargs.keys())])
        values = [character_id] + list(kwargs.values())
        async with self.pool.acquire() as conn:
            row = await conn.fetchrow(f"UPDATE characters SET {set_clause} WHERE id = $1 RETURNING "*, *values)
            return dict(row)

    async def add_item(self, character_id: int, item_type: str, name: str, quantity: int = 1, **kwargs) -> Dict:
        async with self.pool.acquire() as conn:
            existing = await conn.fetchrow("SELECT * FROM items WHERE character_id = $1 AND name = $2", character_id, name)
            if existing:
                row = await conn.fetchrow("UPDATE items SET quantity = quantity + $1 WHERE id = $2 RETURNING """, quantity, existing['id'])
            else:
                row = await conn.fetchrow("INSERT INTO items (character_id, item_type, name, quantity, damage_bonus, defense_bonus) VALUES ($1, $2, $3, $4, $5, $6) RETURNING *", character_id, item_type, name, quantity, kwargs.get('damage_bonus', 0), kwargs.get('defense_bonus', 0))
            return dict(row)

    async def get_character_items(self, character_id: int) -> List[Dict]:
        async with self.pool.acquire() as conn:
            rows = await conn.fetch("SELECT * FROM items WHERE character_id = $1 ORDER BY item_type, name", character_id)
            return [dict(row) for row in rows]

    async def create_expedition(self, character_id: int, location: str, max_rooms: int = 5) -> Dict:
        async with self.pool.acquire() as conn:
            row = await conn.fetchrow("INSERT INTO expeditions (character_id, location, max_rooms) VALUES ($1, $2, $3) RETURNING *", character_id, location, max_rooms)
            return dict(row)

    async def get_active_expedition(self, character_id: int) -> Optional[Dict]:
        async with self.pool.acquire() as conn:
            row = await conn.fetchrow("SELECT * FROM expeditions WHERE character_id = $1 AND status = 'active'", character_id)
            return dict(row) if row else None

    async def update_expedition(self, expedition_id: int, **kwargs) -> Dict:
        set_clause = ", ".join([f"{k} = ${i+2}" for i, k in enumerate(kwargs.keys())])
        values = [expedition_id] + list(kwargs.values())
        async with self.pool.acquire() as conn:
            row = await conn.fetchrow(f"UPDATE expeditions SET {set_clause} WHERE id = $1 RETURNING "*, *values)
            return dict(row)
# config.py - Конфигурация
import os
from dataclasses import dataclass

BOT_TOKEN = "8446747048:AAECJbOboAm5aXOqB5afTrWeq77uOPJ6JGw"
DB_PASSWORD = "xibhu6-zimjyz-fEzqyh"

@dataclass
class ClassConfig:
    name: str
    strength_bonus: int
    agility_bonus: int
    intelligence_bonus: int
    starting_recipes: list

# Конфигурация классоТ
CLASSES = {
    'engineer': ClassConfig(
        name='Инженер',
        strength_bonus=0,
        agility_bonus=0, 
        intelligence_bonus=2,
        starting_recipes=['Заточка', 'Самодельная ловушка']
    ),
    'stalker': ClassConfig(
        name='Сталкер',
        strength_bonus=0,
        agility_bonus=2,
        intelligence_bonus=0,
        starting_recipes=[]
    ),
    'medic': ClassConfig(
        name='Медик', 
        strength_bonus=0,
        agility_bonus=1,
        intelligence_bonus=1,
        starting_recipes=['Чистый бинт', 'Стимулятор']
    )
}

# Локации для зылазок
LOCATIONS = {
    'suburb': {
        'name': 'Заброшенный пригород',
        'risk': 'low',
        'energy_cost': 20,
        'enemies': ['dog'],
        'loot': ['хлам', 'тряпки', 'консервы']
    },
    'hospital': {
        'name': 'Старая больница', 
        'risk': 'medium',
        'energy_cost': 30,
        'enemies': ['toxic_crawler', 'mutant_patient'],
        'loot': ['антисептик', 'бинты', 'неизвестные_химикаты']
    },
    'mall': {
        'name': 'Торговый центр',
        'risk': 'medium', 
        'energy_cost': 35,
        'enemies': ['raider', 'dog_pack'],
        'loot': ['изолента', 'батарейки', 'хлам']
    }
}

# Враги и информация о игре
ENEMIES = {
    'dog': {
        'name': 'Одичавшая собака',
        'health': 30,
        'damage': (5, 8),
        'loot': ['обрывки кожи']
    },
    'raider': {
        'name': 'Мародёр-одиночка',
        'health': 50,
        'damage': (10, 15),
        'loot': ['хлам', 'консервы']
    },
    'toxic_crawler': {
        'name': 'Токсичный ползун',
        'health': 70,
        'damage': (8, 10),
        'loot': ['слизь_мутанта']
    }
}
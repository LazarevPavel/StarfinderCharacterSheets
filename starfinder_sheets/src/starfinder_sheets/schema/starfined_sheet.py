from dataclasses import dataclass, field
from typing import Optional, List


@dataclass
class PersonInfo:
    """ Персональная информация о персонаже """
    name: str = ''
    race: str = ''
    theme: str = ''
    class_: str = ''
    size: str = ''
    speed: str = ''
    level: int = 1
    experience: int = 0


@dataclass
class Characteristics:
    """ Характеристики персонажа"""
    # Сила
    strength: Optional[int] = None
    # Ловкость
    dexterity: Optional[int] = None
    # Выносливость
    endurance: Optional[int] = None
    # Интеллект
    intelligence: Optional[int] = None
    # Мудрость
    wisdom: Optional[int] = None
    # Харизма
    charisma: Optional[int] = None

@dataclass
class Initiative:
    """ Инициатива персонажа """
    other_modifier: int = 0
    # другие модификаторы

@dataclass
class HealthAndDetermination:
    """ Здоровье и решимость персонажа """

    # максимальные и текущие пункты живучести
    max_vitality_points: int = 0
    vitality_points: int = 0

    # максимальные и текущие пункты здоровья
    max_health_points: int = 0
    health_points: int = 0

    # максимальные и текущие пункты решимости
    max_determination_points: int = 0
    determination_points: int = 0


@dataclass
class ArmorClass:
    """ Класс брони персонажа """

    # энергетический бонус брони и другие бонусы
    energy_bonus: int = 0
    energy_other_bonus: int = 0

    # кинетический бонус брони и другие бонусы
    kinetic_bonus: int = 0
    kinetic_other_bonus: int = 0

    # снижение урона
    damage_reduction: str = ''
    # устойчивости
    sustainability: str = ''


@dataclass
class Attack:
    """ Модификаторы атаки персонажа """
    # Базовый модификатор атаки
    base_attack_mod: int = 0

    # Другие модификаторы ближнего, дальнего и метательного боя
    melee_other_mod: int = 0
    range_other_mod: int = 0
    throw_other_mod: int = 0


@dataclass
class Skill:
    """ Один навык персонажа"""
    # Название навыки
    name: str = ''
    # Наименование характеристики, от которой зависит навык
    characteristic_dependence: str = ''
    # Классовый навык?
    is_class: bool = False
    # Требуется изучение?
    need_learning: bool = False
    # Изучен?
    is_learned: bool = False
    # Вложенные пункты
    skill_points: int = 0
    # Другой модификатор
    other_modifier: int = 0


@dataclass
class Skills:
    """ Набор навыков персонажа """
    # Количество навыков за каждый уровень
    base_skill_points_per_level: int = 0
    # Навыки
    skills: List[Skill] = field(default_factory=lambda: [])


@dataclass
class GeneralParams:
    person_info: PersonInfo
    characteristics: Characteristics
    initiative: Initiative
    health_and_determination: HealthAndDetermination
    armor_class: ArmorClass
    attack: Attack
    skills: Skills


@dataclass
class StarfinderSheetData:
    """ Вся информация о персонаже """
    general: GeneralParams

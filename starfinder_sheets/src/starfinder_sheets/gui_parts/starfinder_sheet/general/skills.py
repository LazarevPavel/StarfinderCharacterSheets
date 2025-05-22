from typing import List

import toga
from toga.style import Pack
from toga.style.pack import COLUMN, ROW
from toga.widgets.divider import Divider

from toga.widgets.label import Label
from toga.widgets.numberinput import NumberInput
from toga.widgets.switch import Switch
from .сharacteristics import Characteristics
from ....logic.sheet import StarfinderSheetLogic
from ....schema.starfined_sheet import Skill as SkillSchema, Skills as SkillsSchema


class Skill(toga.Box):
    """ Навык персонажа """

    def __init__(self, data: SkillSchema, skills_container: 'Skills'):
        self.name: str = data.name or ''
        self.characteristic_dependence: str = data.characteristic_dependence or ''
        self.is_class: bool = data.is_class if data.is_class is not None else False
        self.need_learning: bool = data.need_learning if data.need_learning is not None else False
        self.is_learned: bool = data.is_learned if data.is_learned is not None else False
        self.skill_points: int = data.skill_points or 0
        self.other_modifier: int = data.other_modifier or 0

        self.skills_container = skills_container

        total_skill_modifier = self.total_skill_modifier
        self.total_field = Label(
            id=f'{self.name}_total_field',
            text=f'+{total_skill_modifier}' if total_skill_modifier > 0 else f'{total_skill_modifier}',
            style=Pack(font_size=20, width=80)
        )

        super().__init__(id=f'{self.name}_skill', style=Pack(direction=COLUMN, margin=5))

    @property
    def characteristic_modifier(self):
        """ Модификатор характеристики, от которой зависит навык """
        characteristic_value = getattr(self.skills_container.characteristics, self.characteristic_dependence, 0) or 0
        return StarfinderSheetLogic.calculate_characteristic_modifier(characteristic_value)

    @property
    def total_skill_modifier(self):
        """ Итоговый модификатор навыка """
        total_skill_modifier = self.skill_points + self.characteristic_modifier + self.other_modifier
        if self.is_class:
            total_skill_modifier += 2
        if self.need_learning and not self.is_learned:
            total_skill_modifier -= 8
        return total_skill_modifier

    def recalculate(self, *args, **kwargs):
        """ Пересчитаем итоговое количество очков навыка """
        total_skill_modifier = self.total_skill_modifier
        self.total_field.text = f'+{total_skill_modifier}' if total_skill_modifier > 0 else f'{total_skill_modifier}'

    def on_change_skill_points(self, widget):
        """ Обработчик изменений количества пунктов в навыке """
        self.skill_points = widget.value or 0
        if self.skill_points == 0:
            self.is_learned = False
        else:
            self.is_learned = True
        self.recalculate()

    def on_change_other_modifier(self, widget):
        """ Обработчик изменений в прочем модификаторе навыка """
        self.other_modifier = widget.value or 0
        self.recalculate()

    def on_change_is_class(self, widget):
        """ Обработчик переключения признака "Классовый" в навыке """
        self.is_class = widget.value or False
        self.recalculate()

    def on_change_need_learning(self, widget):
        """ Обработчик переключения признака "Требуется изучение" в навыке"""
        self.need_learning = widget.value or False
        self.recalculate()

    def build(self):
        """ Построить отображение """
        skill_name = f'{self.name.upper()}'
        name_label = Label(skill_name, style=Pack(font_size=10, font_weight='bold'))

        skill_point_label = Label('Пункты:', style=Pack(margin_left=5, font_size=10))
        other_modifier_label = Label('Другое:', style=Pack(margin_left=5, font_size=10))

        skill_points_field = NumberInput(
            id=f'{self.name}_skill_points_field',
            value=self.skill_points,
            on_change=self.on_change_skill_points
        )
        other_modifier_field = NumberInput(
            id=f'{self.name}_other_modifier_field',
            value=self.other_modifier,
            on_change=self.on_change_other_modifier
        )

        is_class_bool_field = Switch(
            id=f'{self.name}_is_class_bool_field',
            text='Классовый',
            value=self.is_class,
            style=Pack(margin_left=10, font_size=10),
            on_change=self.on_change_is_class
        )
        need_learning_bool_field = Switch(
            id=f'{self.name}_need_learing_bool_field',
            text='Требуется изучение',
            value=self.need_learning,
            style=Pack(margin_left=10, font_size=10),
            on_change=self.on_change_need_learning
        )

        # Кладём все объекты с полями в бокс
        fields_box = toga.Box(style=Pack(direction=ROW, margin=5, vertical_align_items='center'))
        fields_box.add(
            self.total_field,

            skill_point_label,
            skill_points_field,

            other_modifier_label,
            other_modifier_field,
        )

        # Формируем отдельный Box для чекбоксов
        checkboxes_box = toga.Box(style=Pack(direction=ROW, margin=5))
        checkboxes_box.add(
            is_class_bool_field,
            need_learning_bool_field,
        )

        self.add(
            name_label,
            fields_box,
            checkboxes_box,
        )
        return self

    def values(self):
        return dict(
            name=self.name,
            characteristic_dependence=self.characteristic_dependence,
            is_class=self.is_class,
            need_learning=self.need_learning,
            is_learned=self.is_learned,
            skill_points=int(self.skill_points),
            other_modifier=int(self.other_modifier)
        )


class Skills(toga.Box):
    """ Все навыки персонажа """
    def __init__(self, data: SkillsSchema, characteristics: Characteristics):
        self.base_skill_points_per_level = data.base_skill_points_per_level or 0

        # связываемся с виджетами, от чьих данных зависим
        self.characteristics = characteristics
        self.characteristics.calculation_childs.append(self)

        self.total_skill_points_label = Label(f'Всего пунктов за уровень:', style=Pack(font_size=10))

        # Для каждого навыка нужен отдельный контейнер
        self.skills: List[Skill] = []
        for skill_data in data.skills:
            self.skills.append(
                Skill(data=skill_data, skills_container=self).build()
            )

        super().__init__(id='skills_box', style=Pack(direction=COLUMN, margin=5))

    @property
    def total_skill_points_per_level(self):
        """ Общее количество пунктов за уровень """
        intelligence_mod = StarfinderSheetLogic.calculate_characteristic_modifier(self.characteristics.intelligence) or 0
        return max(0, self.base_skill_points_per_level + intelligence_mod)

    def recalculate_total_skill_points(self, widget=None):
        """ Пересчитать общее количество пунктов за уровень и отобразить """
        self.total_skill_points_label.text = f'Всего пунктов за уровень: {self.total_skill_points_per_level}'

    def on_change_base_skill_points_per_level(self, widget):
        """ Обработка изменения базового количества пунктов за уровень """
        self.base_skill_points_per_level = widget.value or 0
        self.recalculate_total_skill_points()

    def recalculate(self, *args, **kwargs):
        """ Пересчитать всё зависимое от внешних источников """
        self.recalculate_total_skill_points()

        characteristic_dependence = kwargs.get('characteristic_dependence')
        for skill in self.skills:
            if characteristic_dependence and skill.characteristic_dependence == characteristic_dependence:
                skill.recalculate()
            elif not characteristic_dependence:
                skill.recalculate()

    def build(self):
        """ Построить отображение """
        self.recalculate_total_skill_points()

        label = Label('НАВЫКИ', style=Pack(font_size=15))
        base_skill_points_per_level_label = Label('Базовые пункты от класса за уровень', style=Pack(font_size=10))

        base_skill_points_per_level_field = NumberInput(
            id='base_skill_points_per_level_field',
            min=0,
            value=self.base_skill_points_per_level,
            on_change=self.on_change_base_skill_points_per_level,
            style=Pack(width=100, margin=5)
        )

        self.add(
            label,
            Divider(),
            self.total_skill_points_label,
            base_skill_points_per_level_label,
            base_skill_points_per_level_field,
            *self.skills
        )
        return self

    @property
    def values(self):
        return dict(
            base_skill_points_per_level=int(self.base_skill_points_per_level),
            skills=[
                skill.values() for skill in self.skills
            ]
        )

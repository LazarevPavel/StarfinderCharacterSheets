from typing import Optional

import toga
from toga.style import Pack
from toga.style.pack import COLUMN, ROW
from toga.widgets.divider import Divider

from ....logic.sheet import StarfinderSheetLogic
from ....schema.starfined_sheet import Characteristics as CharacteristicsSchema


class Characteristics(toga.Box):
    """ Характеристики персонажа"""

    ONE_CHAR_BOX_STYLE = Pack(direction=ROW, padding=5, gap=5)

    def __init__(self, data: CharacteristicsSchema):
        super().__init__(id='characteristics_box', style=Pack(direction=COLUMN, padding=5))

        # Сила
        self.strength: Optional[int] = data.strength or None
        # Ловкость
        self.dexterity: Optional[int] = data.dexterity or None
        # Выносливость
        self.endurance: Optional[int] = data.endurance or None
        # Интеллект
        self.intelligence: Optional[int] = data.intelligence or None
        # Мудрость
        self.wisdom: Optional[int] = data.wisdom or None
        # Харизма
        self.charisma: Optional[int] = data.charisma or None

        # сюда должны добавляться виджеты, данные в которых зависят от данных этого виджета
        self.calculation_childs = []

        self.init_characteristics()

    @staticmethod
    def characteristic_modifier(characteristic_value: int):
        return StarfinderSheetLogic.calculate_characteristic_modifier(characteristic_value)

    def set_modifier(self, widget):
        """ Обновляет модификатор характеристики от её значения"""
        if widget.id == 'strength_input':
            self.strength = widget.value
            self.strength_mod_field.value = self.characteristic_modifier(widget.value)
            self.recalculate(characteristic_dependence='strength')
        if widget.id == 'dexterity_input':
            self.dexterity = widget.value
            self.dexterity_mod_field.value = self.characteristic_modifier(widget.value)
            self.recalculate(characteristic_dependence='dexterity')
        if widget.id == 'endurance_input':
            self.endurance = widget.value
            self.endurance_mod_field.value = self.characteristic_modifier(widget.value)
            self.recalculate(characteristic_dependence='endurance')
        if widget.id == 'intelligence_input':
            self.intelligence = widget.value
            self.intelligence_mod_field.value = self.characteristic_modifier(widget.value)
            self.recalculate(characteristic_dependence='intelligence')
        if widget.id == 'wisdom_input':
            self.wisdom = widget.value
            self.wisdom_mod_field.value = self.characteristic_modifier(widget.value)
            self.recalculate(characteristic_dependence='widsom')
        if widget.id == 'charisma_input':
            self.charisma = widget.value
            self.charisma_mod_field.value = self.characteristic_modifier(widget.value)
            self.recalculate(characteristic_dependence='charisma')

    def recalculate(self, *args, **kwargs):
        """ Пересчёт характеристик """
        # Вызов пересчёта всех зависимых отображений
        for child in self.calculation_childs:
            child.recalculate(*args, **kwargs)

    def init_strength(self):
        self.strength_label = toga.Label('СИЛА', style=Pack(font_size=10, width=120))
        self.strength_field = toga.NumberInput(
            id='strength_input',
            min=0,
            value=self.strength,
            on_change=self.set_modifier,
            style=Pack(width=50)
        )
        self.strength_mod_field = toga.NumberInput(
            id='strength_mod_input',
            value=self.characteristic_modifier(self.strength),
            readonly=True,
            style=Pack(width=50)
        )

    def init_dexterity(self):
        self.dexterity_label = toga.Label('ЛОВКОСТЬ', style=Pack(font_size=10, width=120))
        self.dexterity_field = toga.NumberInput(
            id='dexterity_input',
            min=0,
            value=self.dexterity,
            on_change=self.set_modifier,
            style = Pack(width=50)
        )
        self.dexterity_mod_field = toga.NumberInput(
            id='dexterity_mod_input',
            value=self.characteristic_modifier(self.dexterity),
            readonly=True,
            style=Pack(width=50)
        )

    def init_endurance(self):
        self.endurance_label = toga.Label('ВЫНОСЛИВОСТЬ', style=Pack(font_size=10, width=120))
        self.endurance_field = toga.NumberInput(
            id='endurance_input',
            min=0,
            value=self.endurance,
            on_change=self.set_modifier,
            style=Pack(width=50)
        )
        self.endurance_mod_field = toga.NumberInput(
            id='endurance_mod_input',
            value=self.characteristic_modifier(self.endurance),
            readonly=True,
            style=Pack(width=50)
        )

    def init_intelligence(self):
        self.intelligence_label = toga.Label('ИНТЕЛЛЕКТ', style=Pack(font_size=10, width=120))
        self.intelligence_field = toga.NumberInput(
            id='intelligence_input',
            min=0,
            value=self.intelligence,
            on_change=self.set_modifier,
            style=Pack(width=50)
        )
        self.intelligence_mod_field = toga.NumberInput(
            id='intelligence_mod_input',
            value=self.characteristic_modifier(self.intelligence),
            readonly=True,
            style=Pack(width=50)
        )

    def init_wisdom(self):
        self.wisdom_label = toga.Label('МУДРОСТЬ', style=Pack(font_size=10, width=120))
        self.wisdom_field = toga.NumberInput(
            id='wisdom_input',
            min=0,
            value=self.wisdom,
            on_change=self.set_modifier,
            style=Pack(width=50)
        )
        self.wisdom_mod_field = toga.NumberInput(
            id='wisdom_mod_input',
            value=self.characteristic_modifier(self.wisdom),
            readonly=True,
            style=Pack(width=50)
        )

    def init_charisma(self):
        self.charisma_label = toga.Label('ХАРИЗМА', style=Pack(font_size=10, width=120))
        self.charisma_field = toga.NumberInput(
            id='charisma_input',
            min=0,
            value=self.charisma,
            on_change=self.set_modifier,
            style=Pack(width=50)
        )
        self.charisma_mod_field = toga.NumberInput(
            id='charisma_mod_input',
            value=self.characteristic_modifier(self.charisma),
            readonly=True,
            style=Pack(width=50)
        )

    def init_characteristics(self):
        """ Инициализирует значения характеристик и компоненты интерфейса"""
        self.init_strength()
        self.init_dexterity()
        self.init_endurance()
        self.init_intelligence()
        self.init_wisdom()
        self.init_charisma()

    @property
    def strength_box(self):
        """ Интерфейс для СИЛЫ """
        box = toga.Box(
            id='strength_char_box',
            style=self.ONE_CHAR_BOX_STYLE
        )

        box.add(self.strength_label)
        box.add(self.strength_field)
        box.add(toga.Label('Мод.', style=Pack(font_size=10)))
        box.add(self.strength_mod_field)
        return box

    @property
    def dexterity_box(self):
        """ Интерфейс для ЛОВКОСТИ """
        box = toga.Box(
            id='dexterity_char_box',
            style=self.ONE_CHAR_BOX_STYLE
        )

        box.add(self.dexterity_label)
        box.add(self.dexterity_field)
        box.add(toga.Label('Мод.', style=Pack(font_size=10)))
        box.add(self.dexterity_mod_field)
        return box

    @property
    def endurance_box(self):
        """ Интерфейс для ВЫНОСЛИВОСТИ """
        box = toga.Box(
            id='endurance_char_box',
            style=self.ONE_CHAR_BOX_STYLE
        )

        box.add(self.endurance_label)
        box.add(self.endurance_field)
        box.add(toga.Label('Мод.', style=Pack(font_size=10)))
        box.add(self.endurance_mod_field)
        return box

    @property
    def intelligence_box(self):
        """ Интерфейс для ИНТЕЛЛЕКТА """
        box = toga.Box(
            id='intelligence_char_box',
            style=self.ONE_CHAR_BOX_STYLE
        )

        box.add(self.intelligence_label)
        box.add(self.intelligence_field)
        box.add(toga.Label('Мод.', style=Pack(font_size=10)))
        box.add(self.intelligence_mod_field)
        return box

    @property
    def wisdom_box(self):
        """ Интерфейс для МУДРОСТИ """
        box = toga.Box(
            id='wisdom_char_box',
            style=self.ONE_CHAR_BOX_STYLE
        )

        box.add(self.wisdom_label)
        box.add(self.wisdom_field)
        box.add(toga.Label('Мод.', style=Pack(font_size=10)))
        box.add(self.wisdom_mod_field)
        return box

    @property
    def charisma_box(self):
        """ Интерфейс для ХАРИЗМЫ """
        box = toga.Box(
            id='charisma_char_box',
            style=self.ONE_CHAR_BOX_STYLE
        )

        box.add(self.charisma_label)
        box.add(self.charisma_field)
        box.add(toga.Label('Мод.', style=Pack(font_size=10)))
        box.add(self.charisma_mod_field)
        return box

    def build(self):
        """ Собирает Box из подготовленных элементов """
        label = toga.Label('ХАРАКТЕРИСТИКИ', style=Pack(font_size=15))
        self.add(
            label,
            Divider(),
            self.strength_box,
            self.dexterity_box,
            self.endurance_box,
            self.intelligence_box,
            self.wisdom_box,
            self.charisma_box,
        )
        return self

    @property
    def values(self):
        return dict(
            strength=int(self.strength),
            dexterity=int(self.dexterity),
            endurance=int(self.endurance),
            intelligence=int(self.intelligence),
            wisdom=int(self.wisdom),
            charisma=int(self.charisma),
        )



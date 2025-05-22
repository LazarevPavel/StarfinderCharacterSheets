from toga.style import Pack
from toga.style.pack import COLUMN, ROW
from toga.widgets.box import Box
from toga.widgets.divider import Divider
from toga.widgets.label import Label
from toga.widgets.numberinput import NumberInput
from toga.widgets.textinput import TextInput

from ....schema.starfined_sheet import ArmorClass as ArmorClassSchema

from .сharacteristics import Characteristics
from ....logic.sheet import StarfinderSheetLogic


class ArmorClass(Box):
    """ Класс брони персонажа """

    def __init__(self, data: ArmorClassSchema, characteristics: Characteristics):
        super().__init__(id='armor_class_box', style=Pack(direction=COLUMN, margin=5))

        self.energy_bonus = data.energy_bonus or 0
        self.energy_other_bonus = data.energy_other_bonus or 0

        self.kinetic_bonus = data.kinetic_bonus or 0
        self.kinetic_other_bonus = data.kinetic_other_bonus or 0

        self.energy_total_class = 10
        self.kinetic_total_class = 10
        self.against_maneuver_total_class = 8 + self.kinetic_total_class

        self.damage_reduction = data.damage_reduction or ''
        self.sustainability = data.sustainability or ''

        self.characteristics = characteristics
        self.characteristics.calculation_childs.append(self)

    @property
    def dexterity_modifier(self):
        """ Модификатор характеристики, от которой зависит навык """
        characteristic_value = getattr(self.characteristics, 'dexterity', 0) or 0
        return StarfinderSheetLogic.calculate_characteristic_modifier(characteristic_value)

    def calculate_energy_class(self):
        self.energy_total_class = 10 + self.energy_bonus + self.dexterity_modifier + self.energy_other_bonus
        return self.energy_total_class

    def calculate_kinetic_class(self):
        self.kinetic_total_class = 10 + self.kinetic_bonus + self.dexterity_modifier + self.kinetic_other_bonus
        return self.kinetic_total_class

    def calculate_against_maneuver(self):
        self.against_maneuver_total_class = 8 + self.kinetic_total_class
        self.against_maneuver_label.text = str(self.against_maneuver_total_class)
        return self.against_maneuver_total_class

    def on_change_energy(self, widget):
        if widget.id == 'energy_bonus_field':
            self.energy_bonus = widget.value or 0
        if widget.id == 'energy_other_bonus_field':
            self.energy_other_bonus = widget.value or 0
        self.energy_class_label.text = f'{self.calculate_energy_class()}'

    def on_change_kinetic(self, widget):
        if widget.id == 'kinetic_bonus_field':
            self.kinetic_bonus = widget.value or 0
        if widget.id == 'kinetic_other_bonus_field':
            self.kinetic_other_bonus = widget.value or 0
        self.kinetic_class_label.text = f'{self.calculate_kinetic_class()}'
        self.calculate_against_maneuver()

    def recalculate(self, *args, **kwargs):
        characteristic_dependence = kwargs.get('characteristic_dependence')
        if characteristic_dependence and characteristic_dependence == 'dexterity':
            self.energy_class_label.text = f'{self.calculate_energy_class()}'
            self.kinetic_class_label.text = f'{self.calculate_kinetic_class()}'
            self.calculate_against_maneuver()

    def init_energy(self):
        title_label = Label('ЭКБ (энергетический класс брони)', style=Pack(font_size=10))

        self.energy_class_label = Label(f'{self.calculate_energy_class()}', style=Pack(font_size=20, width=100))

        energy_bonus_label = Label('Бонус брони:', style=Pack(font_size=10, margin_left=15))
        self.energy_bonus_field = NumberInput(
            id='energy_bonus_field',
            value=self.energy_bonus,
            on_change=self.on_change_energy,
            style=Pack(width=50)
        )

        energy_other_bonus_label = Label('Другое:', style=Pack(font_size=10, margin_left=5))
        self.energy_other_bonus_field = NumberInput(
            id='energy_other_bonus_field',
            value=self.energy_other_bonus,
            on_change=self.on_change_energy,
            style=Pack(width=50)
        )

        bonus_box = Box(style=Pack(direction=ROW, margin=5, vertical_align_items='center'))
        bonus_box.add(
            self.energy_class_label,
            energy_bonus_label,
            self.energy_bonus_field,
            energy_other_bonus_label,
            self.energy_other_bonus_field
        )

        box = Box(style=Pack(direction=COLUMN, margin=5))
        box.add(
            title_label,
            bonus_box
        )
        return box

    def init_kinetic(self):
        title_label = Label('ККБ (кинетический класс брони)', style=Pack(font_size=10))

        self.kinetic_class_label = Label(f'{self.calculate_kinetic_class()}', style=Pack(font_size=20, width=100))

        kinetic_bonus_label = Label('Бонус брони:', style=Pack(font_size=10, margin_left=15))
        self.kinetic_bonus_field = NumberInput(
            id='kinetic_bonus_field',
            value=self.kinetic_bonus,
            on_change=self.on_change_kinetic,
            style=Pack(width=50)
        )

        kinetic_other_bonus_label = Label('Другое:', style=Pack(font_size=10, margin_left=5))
        self.kinetic_other_bonus_field = NumberInput(
            id='kinetic_other_bonus_field',
            value=self.kinetic_other_bonus,
            on_change=self.on_change_kinetic,
            style=Pack(width=50)
        )

        bonus_box = Box(style=Pack(direction=ROW, margin=5, vertical_align_items='center'))
        bonus_box.add(
            self.kinetic_class_label,
            kinetic_bonus_label,
            self.kinetic_bonus_field,
            kinetic_other_bonus_label,
            self.kinetic_other_bonus_field
        )

        box = Box(style=Pack(direction=COLUMN, margin=5))
        box.add(
            title_label,
            bonus_box
        )
        return box

    def init_against_maneuver(self):
        title_label = Label('КБ против боевых манёвров:', style=Pack(font_size=10))
        self.against_maneuver_label = Label(
            f'{self.against_maneuver_total_class}',
            style=Pack(font_size=15, margin_left=10)
        )

        self.calculate_against_maneuver()

        box = Box(style=Pack(direction=ROW, margin=5))
        box.add(
            title_label,
            self.against_maneuver_label
        )
        return box

    def init_damage_reduction(self):
        title_label = Label('Снижение урона:', style=Pack(font_size=10))
        self.damage_reduction_field = TextInput(
            value=self.damage_reduction,
            placeholder='Значения, тип урона, причины снижения и т.д.',
            style=Pack(width=300)
        )

        box = Box(style=Pack(direction=ROW, margin=5))
        box.add(
            title_label,
            self.damage_reduction_field,
        )
        return box

    def init_sustainability(self):
        title_label = Label('Устойчивости:', style=Pack(font_size=10))
        self.sustainability_field = TextInput(
            value=self.sustainability,
            placeholder='Виды урона, к которым имеется устойчивость. Степень устойчивости.',
            style=Pack(width=300)
        )

        box = Box(style=Pack(direction=ROW, margin=5))
        box.add(
            title_label,
            self.sustainability_field,
        )
        return box

    def build(self):
        self.add(
            Label('КЛАСС БРОНИ', style=Pack(font_size=15)),
            Divider(),
            self.init_energy(),
            self.init_kinetic(),
            self.init_against_maneuver(),
            self.init_damage_reduction(),
            self.init_sustainability(),
        )
        return self

    @property
    def values(self):
        return dict(
            energy_bonus=int(self.energy_bonus) or 0,
            energy_other_bonus=int(self.energy_other_bonus) or 0,
            kinetic_bonus=int(self.kinetic_bonus) or 0,
            kinetic_other_bonus=int(self.kinetic_other_bonus) or 0,

            damage_reduction=self.damage_reduction_field.value or '',
            sustainability=self.sustainability_field.value or ''
        )


from toga.style import Pack
from toga.style.pack import COLUMN, ROW
from toga.widgets.box import Box
from toga.widgets.divider import Divider
from toga.widgets.label import Label
from toga.widgets.numberinput import NumberInput

from ....schema.starfined_sheet import Attack as AttackSchema
from .сharacteristics import Characteristics
from ....logic.sheet import StarfinderSheetLogic


class Attack(Box):
    """ Модификаторы атаки персонажа """

    def __init__(self, data: AttackSchema, characteristics: Characteristics):
        super().__init__(style=Pack(direction=COLUMN, margin=5))

        # Базовый модификатор атаки
        self.base_attack_mod = data.base_attack_mod or 0

        # Другие модификаторы ближнего, дальнего и метательного боя
        self.melee_other_mod = data.melee_other_mod or 0
        self.range_other_mod = data.range_other_mod or 0
        self.throw_other_mod = data.throw_other_mod or 0

        # Итоговые модификаторы
        self.total_melee_mod = 0
        self.total_range_mod = 0
        self.total_throw_mod = 0

        self.characteristics = characteristics
        self.characteristics.calculation_childs.append(self)

    def recalculate_melee(self):
        self.total_melee_mod = sum(
            [
                self.base_attack_mod,
                StarfinderSheetLogic.calculate_characteristic_modifier(self.characteristics.strength),
                self.melee_other_mod,
            ]
        )
        self.melee_total_mod_label.text = f'+{self.total_melee_mod}' if self.total_melee_mod > 0 else f'{self.total_melee_mod}'

    def recalculate_throw(self):
        self.total_throw_mod = sum(
            [
                self.base_attack_mod,
                StarfinderSheetLogic.calculate_characteristic_modifier(self.characteristics.dexterity),
                self.throw_other_mod,
            ]
        )
        self.throw_total_mod_label.text = f'+{self.total_throw_mod}' if self.total_throw_mod > 0 else f'{self.total_throw_mod}'

    def recalculate_range(self):
        self.total_range_mod = sum(
            [
                self.base_attack_mod,
                StarfinderSheetLogic.calculate_characteristic_modifier(self.characteristics.strength),
                self.range_other_mod,
            ]
        )
        self.range_total_mod_label.text = f'+{self.total_range_mod}' if self.total_range_mod > 0 else f'{self.total_range_mod}'

    def on_change_base_attack(self, widget):
        self.base_attack_mod = widget.value or 0
        self.recalculate_melee()
        self.recalculate_range()
        self.recalculate_throw()

    def on_change_melee(self, widget):
        self.melee_other_mod = widget.value or 0
        self.recalculate_melee()

    def on_change_range(self, widget):
        self.range_other_mod = widget.value or 0
        self.recalculate_range()

    def on_change_throw(self, widget):
        self.throw_other_mod = widget.value or 0
        self.recalculate_throw()

    def recalculate(self, *args, **kwargs):
        characteristic_dependence = kwargs.get('characteristic_dependence')

        if characteristic_dependence == 'strength':
            self.recalculate_melee()
            self.recalculate_throw()
        elif characteristic_dependence == 'dexterity':
            self.recalculate_range()

    def build(self):
        title_label = Label('МОДИФИКАТОРЫ АТАКИ', style=Pack(font_size=15))

        base_attack_label = Label('Базовый модификатор атаки (БМА):', style=Pack(font_size=10))
        self.base_attack_field = NumberInput(
            id='base_attack_field',
            min=0,
            value=self.base_attack_mod,
            on_change=self.on_change_base_attack,
            style=Pack(margin_left=5, width=50)
        )

        melee_title_label = Label('БЛИЖНИЙ БОЙ (СИЛА)')
        self.melee_total_mod_label = Label('Всего:', style=Pack(margin=5, font_size=20, width=100))
        melee_other_mod_label = Label('Доп.', style=Pack(margin_left=10, font_size=10))
        self.melee_other_mod_field = NumberInput(
            id='melee_other_mod_field',
            value=self.melee_other_mod,
            on_change=self.on_change_melee,
            style=Pack(margin_left=5, width=50)
        )

        range_title_label = Label('ДАЛЬНИЙ БОЙ (ЛОВКОСТЬ)')
        self.range_total_mod_label = Label('Всего:', style=Pack(margin=5, font_size=20, width=100))
        range_other_mod_label = Label('Доп.', style=Pack(margin_left=10, font_size=10))
        self.range_other_mod_field = NumberInput(
            id='range_other_mod_field',
            value=self.range_other_mod,
            on_change=self.on_change_range,
            style=Pack(margin_left=5, width=50)
        )

        throw_title_label = Label('МЕТАНИЕ (СИЛА)')
        self.throw_total_mod_label = Label('Всего:', style=Pack(margin=5, font_size=20, width=100))
        throw_other_mod_label = Label('Доп.', style=Pack(margin_left=10, font_size=10))
        self.throw_other_mod_field = NumberInput(
            id='throw_other_mod_field',
            value=self.throw_other_mod,
            on_change=self.on_change_throw,
            style=Pack(margin_left=5, width=50),
        )

        base_attack_box = Box(style=Pack(direction=ROW, margin=5))
        base_attack_box.add(base_attack_label, self.base_attack_field)

        melee_mod_outer_box = Box(style=Pack(direction=COLUMN, margin=5))
        melee_mod_inner_box = Box(style=Pack(direction=ROW, margin=5, vertical_align_items='center'))
        melee_mod_inner_box.add(
            self.melee_total_mod_label,
            melee_other_mod_label,
            self.melee_other_mod_field
        )
        melee_mod_outer_box.add(melee_title_label, melee_mod_inner_box)

        range_mod_outer_box = Box(style=Pack(direction=COLUMN, margin=5))
        range_mod_inner_box = Box(style=Pack(direction=ROW, margin=5, vertical_align_items='center'))
        range_mod_inner_box.add(
            self.range_total_mod_label,
            range_other_mod_label,
            self.range_other_mod_field
        )
        range_mod_outer_box.add(range_title_label, range_mod_inner_box)

        throw_mod_outer_box = Box(style=Pack(direction=COLUMN, margin=5))
        throw_mod_inner_box = Box(style=Pack(direction=ROW, margin=5, vertical_align_items='center'))
        throw_mod_inner_box.add(
            self.throw_total_mod_label,
            throw_other_mod_label,
            self.throw_other_mod_field
        )
        throw_mod_outer_box.add(throw_title_label, throw_mod_inner_box)

        self.recalculate_melee()
        self.recalculate_range()
        self.recalculate_throw()

        self.add(
            title_label,
            Divider(),
            base_attack_box,
            melee_mod_outer_box,
            range_mod_outer_box,
            throw_mod_outer_box,
        )
        return self

    @property
    def values(self):
        return dict(
            base_attack_mod=int(self.base_attack_mod),
            melee_other_mod=int(self.melee_other_mod),
            range_other_mod=int(self.range_other_mod),
            throw_other_mod=int(self.throw_other_mod)
        )

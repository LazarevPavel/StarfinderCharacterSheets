from toga.style import Pack
from toga.style.pack import COLUMN, ROW
from toga.widgets.box import Box
from toga.widgets.divider import Divider
from toga.widgets.label import Label
from toga.widgets.numberinput import NumberInput

from ....schema.starfined_sheet import Initiative as InitiativeSchema

from .сharacteristics import Characteristics
from ....logic.sheet import StarfinderSheetLogic


class Initiative(Box):
    """ Инициатива персонажа """

    def __init__(self, data: InitiativeSchema, characteristics: Characteristics):
        super().__init__(id='initiative_box', style=Pack(direction=COLUMN, margin=5))
        self.other_modifier = data.other_modifier or 0

        self.other_modifier_field = NumberInput(
            id='initiative_other_mod_field',
            value=self.other_modifier,
            on_change=self.on_change_other_modifier,
            style=Pack(margin_left=5, width=50)
        )

        self.total_initiative_label = Label('Всего:', style=Pack(font_size=20, width=120))

        self.characteristics = characteristics
        self.characteristics.calculation_childs.append(self)

    def calculate_total_initiative_modifier(self):
        """ Подсчёт итогового модификатор инициативы """
        characteristic_value = getattr(self.characteristics, 'dexterity', 0) or 0
        dexterity_mod = StarfinderSheetLogic.calculate_characteristic_modifier(characteristic_value)
        return dexterity_mod + (self.other_modifier or 0)

    def recalculate(self, *args, **kwargs):
        """ Пересчёт инициативы """
        characteristic_dependence = kwargs.get('characteristic_dependence')
        if characteristic_dependence and characteristic_dependence == 'dexterity':
            total_initiative_modifier = self.calculate_total_initiative_modifier()
            self.total_initiative_label.text = f'+{total_initiative_modifier}' if total_initiative_modifier > 0 else f'{total_initiative_modifier}'

    def on_change_other_modifier(self, widget):
        """ Обработчик изменения поля другого модификатора """
        self.other_modifier = widget.value
        self.recalculate(characteristic_dependence='dexterity')

    def build(self):
        self.recalculate(characteristic_dependence='dexterity')

        title_label = Label('ИНИЦИАТИВА', style=Pack(font_size=15))

        other_mod_label = Label('МОД. ЛОВКОСТЬ +', style=Pack(margin_left=10, font_size=10))

        initiative_box = Box(style=Pack(direction=ROW, align_items='center'))
        initiative_box.add(
            self.total_initiative_label,
            other_mod_label,
            self.other_modifier_field
        )

        self.add(
            title_label,
            Divider(),
            initiative_box
        )
        return self

    @property
    def values(self):
        return dict(
            other_modifier=int(self.other_modifier)
        )

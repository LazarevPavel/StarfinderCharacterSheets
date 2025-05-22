from toga.widgets.box import Box
from toga.style import Pack
from toga.style.pack import COLUMN, ROW
from toga.widgets.divider import Divider
from toga.widgets.label import Label
from toga.widgets.numberinput import NumberInput

from ....schema.starfined_sheet import HealthAndDetermination as HealthAndDeterminationSchema


class HealthAndDetermination(Box):
    """ Здоровье и решимость персонажа """

    def __init__(self, data: HealthAndDeterminationSchema):
        super().__init__(id='health_and_determination_box', style=Pack(direction=COLUMN, margin=5))

        self.max_vitality_points = data.max_vitality_points or 0
        self.vitality_points = data.vitality_points or 0

        self.max_health_points = data.max_health_points or 0
        self.health_points = data.health_points or 0

        self.max_determination_points = data.max_determination_points or 0
        self.determination_points = data.determination_points or 0

    def on_change(self, widget):
        if widget.id == 'max_vitality_point_field':
            self.max_vitality_points = widget.value
        if widget.id == 'vitality_point_field':
            self.vitality_points = widget.value
        if widget.id == 'max_health_point_field':
            self.max_health_points = widget.value
        if widget.id == 'health_point_field':
            self.health_points = widget.value
        if widget.id == 'max_determination_point_field':
            self.max_determination_points = widget.value
        if widget.id == 'determination_point_field':
            self.determination_points = widget.value

    def init_vitality(self):
        """ Инициализация отображения пунктов живучести """
        vitality_title_label = Label('ЖИВУЧЕСТЬ', style=Pack(font_size=10, width=100))
        max_vitality_label = Label('Максимум:', style=Pack(font_size=10, margin=5))
        vitality_label = Label('Текущие:', style=Pack(font_size=10, margin=5))

        self.max_vitality_points_field = NumberInput(
            id='max_vitality_point_field',
            value=self.max_vitality_points,
            on_change=self.on_change,
            style=Pack(width=50)
        )
        self.vitality_points_field = NumberInput(
            id='vitality_point_field',
            value=self.vitality_points,
            on_change=self.on_change,
            style=Pack(width=50)
        )

        box = Box(style=Pack(direction=ROW, margin=5))
        box.add(
            vitality_title_label,
            max_vitality_label,
            self.max_vitality_points_field,
            vitality_label,
            self.vitality_points_field
        )
        return box

    def init_health(self):
        """ Инициализация отображения пунктов здоровья """
        health_title_label = Label('ЗДОРОВЬЕ', style=Pack(font_size=10, width=100))
        max_label = Label('Максимум:', style=Pack(font_size=10, margin=5))
        current_label = Label('Текущие:', style=Pack(font_size=10, margin=5))

        self.max_health_points_field = NumberInput(
            id='max_health_point_field',
            value=self.max_health_points,
            on_change=self.on_change,
            style=Pack(width=50)
        )
        self.health_points_field = NumberInput(
            id='health_point_field',
            value=self.health_points,
            on_change=self.on_change,
            style=Pack(width=50)
        )

        box = Box(style=Pack(direction=ROW, margin=5))
        box.add(
            health_title_label,
            max_label,
            self.max_health_points_field,
            current_label,
            self.health_points_field
        )
        return box

    def init_determination(self):
        """ Инициализация отображения пунктов решимости """
        title_label = Label('РЕШИМОСТЬ', style=Pack(font_size=10, width=100))
        max_label = Label('Максимум:', style=Pack(font_size=10, margin=5))
        current_label = Label('Текущие:', style=Pack(font_size=10, margin=5))

        self.max_determination_points_field = NumberInput(
            id='max_determination_point_field',
            value=self.max_determination_points,
            on_change=self.on_change,
            style=Pack(width=50)
        )
        self.determination_points_field = NumberInput(
            id='determination_point_field',
            value=self.determination_points,
            on_change=self.on_change,
            style=Pack(width=50)
        )

        box = Box(style=Pack(direction=ROW, margin=5))
        box.add(
            title_label,
            max_label,
            self.max_determination_points_field,
            current_label,
            self.determination_points_field
        )
        return box

    def build(self):
        title_label = Label('ЗДОРОВЬЕ И РЕШИМОСТЬ', style=Pack(font_size=15))

        self.add(
            title_label,
            Divider(),
            self.init_vitality(),
            self.init_health(),
            self.init_determination(),
        )
        return self

    @property
    def values(self):
        return dict(
            max_vitality_points=int(self.max_vitality_points) or 0,
            vitality_points=int(self.vitality_points) or 0,
            max_health_points=int(self.max_health_points) or 0,
            health_points=int(self.health_points) or 0,
            max_determination_points=int(self.max_determination_points) or 0,
            determination_points=int(self.determination_points) or 0,
        )
from toga.style import Pack
from toga.style.pack import COLUMN
from toga.widgets.box import Box
from toga.widgets.label import Label
from toga.widgets.numberinput import NumberInput
from toga.widgets.textinput import TextInput

from ....schema.starfined_sheet import PersonInfo as PersonInfoSchema


class PersonInfo(Box):
    """ Персональная информация о персонаже """

    WIDTH_STYLE = Pack(width=200)

    def __init__(self, data: PersonInfoSchema):
        super().__init__(id='character_person_info', style=Pack(direction=COLUMN, padding=5))

        self.name: str = data.name or ''
        self.race: str = data.race or ''
        self.theme: str = data.theme or ''
        self.class_: str = data.class_ or ''
        self.size: str = data.size or ''
        self.speed: str = data.speed or ''
        self.level: int = data.level or 1
        self.experience: int = data.experience or 0

        self.name_field = TextInput(id='person_name_field', value=self.name,
                                    on_change=self.on_change, style=self.WIDTH_STYLE)
        self.race_field = TextInput(id='person_race_field', value=self.race,
                                    on_change=self.on_change, style=self.WIDTH_STYLE)
        self.theme_field = TextInput(id='person_theme_field', value=self.theme,
                                     on_change=self.on_change, style=self.WIDTH_STYLE)
        self.class_field = TextInput(id='person_class_field', value=self.class_,
                                     on_change=self.on_change, style=self.WIDTH_STYLE)
        self.size_field = TextInput(id='size_class_field', value=self.size,
                                    on_change=self.on_change, style=self.WIDTH_STYLE)
        self.speed_field = TextInput(id='speed_class_field', value=self.speed,
                                     on_change=self.on_change, style=self.WIDTH_STYLE)
        self.level_field = NumberInput(id='person_level_field', min=1, max=20, value=self.level,
                                       on_change=self.on_change, style=self.WIDTH_STYLE)
        self.experience_field = NumberInput(id='person_experience_field', min=0, value=self.experience,
                                            on_change=self.on_change, style=self.WIDTH_STYLE)

    def on_change(self, widget):
        if widget.id == 'person_name_field':
            self.name = widget.value
        if widget.id == 'person_race_field':
            self.race = widget.value
        if widget.id == 'person_theme_field':
            self.theme = widget.value
        if widget.id == 'person_class_field':
            self.class_ = widget.value
        if widget.id == 'person_size_field':
            self.size = widget.value
        if widget.id == 'person_speed_field':
            self.speed = widget.value
        if widget.id == 'person_level_field':
            self.level = widget.value
        if widget.id == 'person_experience_field':
            self.experience = widget.value

    def build(self):
        name_label = Label('Имя', style=Pack(font_size=10))
        race_label = Label('Раса', style=Pack(font_size=10))
        theme_label = Label('Тема', style=Pack(font_size=10))
        class_label = Label('Класс', style=Pack(font_size=10))
        size_label = Label('Размер', style=Pack(font_size=10))
        speed_label = Label('Скорость', style=Pack(font_size=10))
        level_label = Label('Уровень', style=Pack(font_size=10))
        experience_label = Label('Опыт', style=Pack(font_size=10))

        self.add(name_label, self.name_field)
        self.add(race_label, self.race_field)
        self.add(theme_label, self.theme_field)
        self.add(class_label, self.class_field)
        self.add(size_label, self.size_field)
        self.add(speed_label, self.speed_field)
        self.add(level_label, self.level_field)
        self.add(experience_label, self.experience_field)
        return self

    @property
    def values(self):
        return dict(
            name=self.name,
            race=self.race,
            theme=self.theme,
            class_=self.class_,
            size=self.size,
            speed=self.speed,
            level=int(self.level),
            experience=int(self.experience),
        )



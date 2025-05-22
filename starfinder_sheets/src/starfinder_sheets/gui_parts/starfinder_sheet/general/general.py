from toga.style import Pack
from toga.style.pack import COLUMN
from toga.widgets.box import Box
from toga.widgets.button import Button
from toga.widgets.divider import Divider
from toga.widgets.scrollcontainer import ScrollContainer

from .armor_class import ArmorClass
from .attack import Attack
from .health_and_determination import HealthAndDetermination
from .initiative import Initiative as InitiativeBox
from ....schema.starfined_sheet import GeneralParams as GeneralParamsSchema
from .info import PersonInfo as PersonInfoBox
from .сharacteristics import Characteristics as CharacteristicsBox
from .skills import Skills as SkillsBox


class GeneralParams(ScrollContainer):
    """ Основная информация о персонаже """

    TAB_NAME = 'Основное'
    GENERAL_STYLE = Pack(direction=COLUMN)

    def __init__(
            self,
            general_params: GeneralParamsSchema,
            main_sheet
    ):
        # Элементы интерфейса
        self.person_info_box = PersonInfoBox(data=general_params.person_info).build()

        self.characteristics_box = CharacteristicsBox(data=general_params.characteristics).build()

        self.initiative_box = InitiativeBox(
            data=general_params.initiative,
            characteristics=self.characteristics_box
        ).build()

        self.health_and_determination_box = HealthAndDetermination(
            data=general_params.health_and_determination,
        ).build()

        self.armor_class_box = ArmorClass(
            data=general_params.armor_class,
            characteristics=self.characteristics_box,
        ).build()

        self.attack_box = Attack(
            data=general_params.attack,
            characteristics=self.characteristics_box
        ).build()

        self.skills_box = SkillsBox(
            data=general_params.skills,
            characteristics=self.characteristics_box
        ).build()

        save_and_back_button = Button(
            text='Сохранить и закрыть',
            on_press=self.on_press_save_and_close
        )

        content_box = Box(style=Pack(direction=COLUMN))

        # Добавляем все объекты в единый бокс
        content_box.add(
            save_and_back_button,
            Divider(),
            self.person_info_box,
            self.characteristics_box,
            self.initiative_box,
            self.health_and_determination_box,
            self.armor_class_box,
            self.attack_box,
            self.skills_box
        )

        super().__init__(
            content=content_box,
            style=self.GENERAL_STYLE,
        )

        # ссылка на материнский технический общий объект листа персонажа
        self.main_sheet = main_sheet

    def on_press_save_and_close(self, widget):
        self.main_sheet.save(self.main_sheet.gui_parent.data_path)
        self.main_sheet.main_window.content = self.main_sheet.gui_parent

    def get_content(self):
        return dict(
            person_info=self.person_info_box,
            characteristics=self.characteristics_box,
            initiative=self.initiative_box,
            health_and_determination=self.health_and_determination_box,
            armor_class=self.armor_class_box,
            attack=self.attack_box,
            skills=self.skills_box,
        )

    @property
    def values(self):
        return dict(
            person_info=self.person_info_box.values,
            characteristics=self.characteristics_box.values,
            initiative=self.initiative_box.values,
            health_and_determination=self.health_and_determination_box.values,
            armor_class=self.armor_class_box.values,
            attack=self.attack_box.values,
            skills=self.skills_box.values,
        )

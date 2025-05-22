from pathlib import Path
from typing import Dict

from toga.style import Pack
from toga.style.pack import COLUMN
from toga.widgets.box import Box
from toga.widgets.button import Button
from toga.widgets.detailedlist import DetailedList
from toga.window import Window, MainWindow

from .starfinder_sheet.starfindersheet import StarfinderSheet
from ..fixture.starfinder_sheet import starfinder_sheet_fixture
from ..logic.sheet_file_manager import SheetFileManager
from ..logic.sheet_utils import find_and_read_all_sheets, get_character_name, dict_to_dataclass
from ..schema.sheet import SheetData


class CharactersListBox(Box):
    """ Главный экран - список существующих на устройстве персонажей """

    class OnWindowCloseHandler:
        def __init__(self, data_path: str, *containers_to_refresh):
            self.data_path = data_path
            self.containers_to_refresh = list(containers_to_refresh)

        def __call__(self, window, **kwargs) -> bool:
            window.content.save(self.data_path)
            for container in self.containers_to_refresh:
                container.refresh()
            return True

    def __init__(self, data_path: Path, gui_parent: MainWindow):
        super().__init__(style=Pack(direction=COLUMN))

        # путь поиска файлов
        self.data_path = str(data_path)

        # листы персонажей в датакласс формате, ключом выступает имя файла (id)
        self.sheets: Dict[str, SheetData] = {}

        # сопоставление строки интерфейса и датакласса
        self.sheet_row_map: Dict[int, SheetData] = {}

        self.sheets_list = DetailedList(
            id='sheets_detailed_list',
            data=[]
        )

        self.get_sheets(self.data_path)
        self.fill_sheets_list()

        # ссылка на породивший нас объект (в нашем случае MainWindow)
        self.gui_parent = gui_parent

    def get_sheets(self, data_path: str):
        """ Найти и считать существующие листы персонажа """
        sheets_list = find_and_read_all_sheets(data_path)

        self.sheets = {}
        for sheet in sheets_list:
            if sheet.get('type', '') == 'Starfinder':
                obj = dict_to_dataclass(sheet)
                self.sheets[obj.id] = obj

    def fill_sheets_list(self):
        """ Наполнение непосредственно списока доступных персонажей на устройстве """
        # сразу обнуляем, т.к. будем вызывать не один раз
        self.sheets_list.data = []
        self.sheet_row_map = {}

        for sheet_data in self.sheets.values():
            _id = sheet_data.id
            obj = {
                'icon': None,
                'title': get_character_name(sheet_data),
                'subtitle': sheet_data.type,
                'id': _id
            }
            self.sheet_row_map[_id] = sheet_data
            self.sheets_list.data.append(obj)

    def open_character_screen(self, sheet_container: StarfinderSheet):
        """ Открыть переданный лист персонажа в новом окне """
        self.gui_parent.content = sheet_container

    def open_character(self):
        """ Открыть выбранный лист персонажа """
        if self.sheets_list.selection:
            selected_sheet = self.sheet_row_map.get(
                self.sheets_list.selection.id,
            )
            sheet_container = StarfinderSheet(selected_sheet, main_window=self.gui_parent, gui_parent=self)
            self.open_character_screen(sheet_container)

    def create_character(self):
        """ Создать нового персонажа """
        sheet_container = StarfinderSheet(starfinder_sheet_fixture, main_window=self.gui_parent, gui_parent=self)
        self.open_character_screen(sheet_container)

    def delete_character(self):
        if self.sheets_list.selection:
            _id = self.sheets_list.selection.id
            deleter = SheetFileManager(self.data_path)
            deleter.delete(sheet_id=_id)
        self.refresh()

    def on_press_open_button(self, widget):
        """ Реакция на нажатие кнопки "Открыть" """
        self.open_character()

    def on_press_create_button(self, widget):
        """ Реакция на нажатие кнопки "Создать нового персонажа" """
        self.create_character()

    def on_press_delete_button(self, widget):
        """ Реакция на нажатие кнопки "Удалить персонажа" """
        self.delete_character()

    def build(self):
        """ Построение сцены для отображения """
        open_button = Button(
            id='open_character_button',
            text='Открыть',
            on_press=self.on_press_open_button,
        )

        create_button = Button(
            id='create_character_button',
            text='Создать нового персонажа',
            on_press=self.on_press_create_button,
        )

        delete_button = Button(
            id='delete_character_button',
            text='Удалить персонажа',
            on_press=self.on_press_delete_button,
        )

        self.add(
            self.sheets_list,
            open_button,
            create_button,
            delete_button,
        )

        return self

    def refresh(self) -> None:
        """ Обновление рендера """
        super().refresh()
        self.get_sheets(self.data_path)
        self.fill_sheets_list()

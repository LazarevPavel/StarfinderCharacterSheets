from typing import Optional

from toga.widgets.optioncontainer import OptionContainer, OptionItem
from toga.window import MainWindow

from .general.general import GeneralParams
from ...logic.sheet_file_manager import SheetFileManager
from ...schema.sheet import SheetData


class StarfinderSheet(OptionContainer):

    SHEET_TYPE = 'Starfinder'

    def __init__(self, sheet: Optional[SheetData], main_window: MainWindow, gui_parent):
        self.sheet_id = sheet.id
        self.sheet_data = sheet.sheet_data

        # ссылки на главное окно, которое нужно перенаполнять контентом и на папочку, вызвавшего этот лист персонажа
        self.main_window = main_window
        self.gui_parent = gui_parent

        self.general_params_box = GeneralParams(
            general_params=self.sheet_data.general,
            main_sheet=self
        )

        super().__init__(
            id='main_sheet',
            content=[
                OptionItem(self.general_params_box.TAB_NAME, self.general_params_box)
            ]
        )

    @property
    def values(self):
        return dict(
            id=self.sheet_id,
            type=self.SHEET_TYPE,
            sheet_data=dict(
                general=self.general_params_box.values
            )
        )

    def save(self, data_path: str):
        """ Запись листа персонажа в файл """
        #print(data_path)
        sheet_dict = self.values
        saver = SheetFileManager(data_path)
        success = saver.save(sheet_dict)
        return success

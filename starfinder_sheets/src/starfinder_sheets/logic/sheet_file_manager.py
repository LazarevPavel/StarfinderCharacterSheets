import json
import os.path
from datetime import datetime
from typing import Dict


class SheetFileManager:
    """ Класс записывает лист персонажа в файл """

    FILENAME_PREFIX = 'sheet'

    def __init__(self, path: str):
        self.path = path

        if not os.path.exists(self.path):
            os.makedirs(self.path)

    def make_file_name(self, sheet_id: int) -> str:
        return f'{self.FILENAME_PREFIX}_{sheet_id}.json'

    def make_file_path(self, sheet_id: int) -> str:
        filename = self.make_file_name(sheet_id)
        return f'{self.path}\\{filename}'

    def save(self, sheet: Dict) -> str:
        """ Запись листа персонажа в файл """
        sheet_id = sheet.get(
            'id',
            int(datetime.now().timestamp())
        )
        if not sheet_id:
            sheet_id = int(datetime.now().timestamp())
        sheet['id'] = sheet_id if not sheet['id'] else sheet['id']

        filename = self.make_file_name(sheet_id)
        filepath = self.make_file_path(sheet_id)

        with open(filepath, 'w') as outfile:
            json_sheet = json.dumps(sheet)
            outfile.write(json_sheet)
        return filename

    def delete(self, sheet_id: int) -> bool:
        """ Удаляет файл с листом персонажа """
        if sheet_id:
            filepath = self.make_file_path(sheet_id)
            if os.path.exists(filepath):
                os.remove(filepath)
            return True
        return False


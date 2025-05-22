import dataclasses
import json
import os
from typing import List, Dict

from dacite import from_dict

from ..schema.sheet import SheetData


def dataclass_from_dict(klass, d):
    """ Превратить словарь в датакласс """
    return from_dict(data_class=klass, data=d)


def dict_to_dataclass(sheet: Dict):
    """ Переводит данные листа из словаря в датакласс """
    return dataclass_from_dict(SheetData, sheet)


def find_and_read_all_sheets(path: str) -> List[Dict]:
    """ Найти и вычитать все имеющиеся листы персонажей """
    sheets = []

    for root, dirs, files in os.walk(path):
        for filename in files:
            if filename.startswith('sheet') and filename.endswith('.json'):
                file_path = path + '\\' + str(filename)
                with open(file_path, 'r') as f:
                    json_sheet = f.read()
                    sheets.append(json.loads(json_sheet))
    return sheets


def get_character_name(sheet: SheetData) -> str:
    """ Получает имя персонажа методом, зависящим от типа листа """
    if sheet.type == 'Starfinder':
        return sheet.sheet_data.general.person_info.name or ''
    return ''

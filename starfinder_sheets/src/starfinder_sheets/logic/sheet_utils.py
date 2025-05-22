import json
from pathlib import Path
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
    """Найти и прочитать все листы персонажей с обработкой ошибок"""
    sheets = []
    path_obj = Path(path)  # Используем pathlib для кросс-платформенности

    if not path_obj.exists():
        print(f"Директория {path} не существует!")
        return sheets

    try:
        # Ищем только в указанной директории (без рекурсии)
        for file in path_obj.glob('sheet_*.json'):
            try:
                with open(file, 'r', encoding='utf-8') as f:
                    data = json.load(f)  # Читаем и парсим за один шаг
                    sheets.append(data)
            except (json.JSONDecodeError, UnicodeDecodeError) as e:
                print(f"Ошибка чтения файла {file}: {e}")
            except Exception as e:
                print(f"Неожиданная ошибка с файлом {file}: {e}")

    except Exception as e:
        print(f"Ошибка при сканировании директории: {e}")

    return sheets


def get_character_name(sheet: SheetData) -> str:
    """ Получает имя персонажа методом, зависящим от типа листа """
    if sheet.type == 'Starfinder':
        return sheet.sheet_data.general.person_info.name or ''
    return ''

import json
import logging
from datetime import datetime
from pathlib import Path
from typing import List, Dict


class SheetFileManager:
    """Менеджер файлов для Android через Toga"""

    FILENAME_PREFIX = 'sheet'

    def __init__(self):
        from toga import App
        self.base_dir = App.app.paths.data
        self.base_dir.mkdir(exist_ok=True)
        logging.info(f"Рабочая директория: {self.base_dir}")

    def _make_filepath(self, sheet_id: int) -> Path:
        return self.base_dir / f"{self.FILENAME_PREFIX}_{sheet_id}.json"

    def save_sheet(self, data: Dict) -> bool:
        """Безопасное сохранение с обработкой всех исключений"""
        try:
            sheet_id = data.get('id') or int(datetime.now().timestamp())
            data['id'] = sheet_id

            filepath = self._make_filepath(sheet_id)

            with open(filepath, 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=2)

            logging.info(f"Сохранён файл: {filepath.name}")
            return True
        except Exception as e:
            logging.error(f"Ошибка сохранения: {e}")
            return False

    def load_all_sheets(self) -> List[Dict]:
        """Загрузка всех файлов с обработкой ошибок"""
        sheets = []
        try:
            for file in self.base_dir.glob(f"{self.FILENAME_PREFIX}_*.json"):
                try:
                    with open(file, 'r', encoding='utf-8') as f:
                        sheets.append(json.load(f))
                except json.JSONDecodeError:
                    logging.warning(f"Повреждённый файл: {file.name}")
                except Exception as e:
                    logging.error(f"Ошибка чтения {file.name}: {e}")
        except Exception as e:
            logging.error(f"Ошибка сканирования директории: {e}")

        return sheets

    def clear_all_sheets(self) -> int:
        """Удаление всех файлов, возвращает количество удалённых"""
        deleted = 0
        for file in self.base_dir.glob(f"{self.FILENAME_PREFIX}_*.json"):
            try:
                file.unlink()
                deleted += 1
            except Exception as e:
                logging.error(f"Ошибка удаления {file.name}: {e}")
        return deleted

    def delete(self, sheet_id: int) -> bool:
        """Удаляет файл с обработкой ошибок"""
        if not sheet_id:
            return False

        try:
            filepath = self._make_filepath(sheet_id)
            if filepath.exists():
                filepath.unlink()
            return True
        except Exception as e:
            print(f"Ошибка удаления: {e}")
            return False

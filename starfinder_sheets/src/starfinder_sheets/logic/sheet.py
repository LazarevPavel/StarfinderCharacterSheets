from typing import Optional


class StarfinderSheetLogic:

    @staticmethod
    def calculate_characteristic_modifier(value: int) -> Optional[int]:
        """ Производит подсчёт модификатора характеристики по её значению """
        if value is not None:
            return (value - 10) // 2
        return None
from dataclasses import dataclass
from typing import Union, Optional

from .starfined_sheet import StarfinderSheetData


@dataclass
class SheetData:
    """ Лист персонажа со всеми техническими данными """
    id: Optional[int]
    type: str
    sheet_data: Union[StarfinderSheetData]

"""
Character sheets for Starfinder roleplaying game
"""

import toga
from .gui_parts.characters_list import CharactersListBox

# TODO: ОКАЗЫВАЕТСЯ БЛЯТЬ НЕЛЬЗЯ ОТКРЫВАТЬ НОВЫЕ ОКНА НА МОБИЛЬНЫХ УСТРОЙСТРОВАХ СУКААААААААА!!!!!!!!
#   надо ебать его в рот постоянно обновлять контент MainWindow, ну охуеть просто блять


class Starfindercharactersheets(toga.App):
    def startup(self):
        self.main_window = toga.MainWindow(title=self.formal_name)

        characters_list = CharactersListBox(self.paths.data, gui_parent=self.main_window).build()

        self.main_window.content = characters_list
        self.main_window.show()


def main():
    return Starfindercharactersheets()

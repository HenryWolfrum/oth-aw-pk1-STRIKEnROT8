import sys
import input_handler
import renderer
import menu_navigator
import game_manager
import collision_handler
import highscore_manager
import config_manager
import os

os.system('cls')
os.system('title STRIKE+ROT8')

# Config laden
mainCFG = config_manager.ConfigManager()

# Initiale Größe ermitteln
wind_size = os.get_terminal_size()
GAME_WIDTH = wind_size.columns
GAME_HEIGHT = wind_size.lines


#Setzt alle Hauptreferenzen mit entsprechenden Übergabewerten
def initialize_game(width, height):

    mainCH = collision_handler.CollisionHandler(width, height)
    mainRend = renderer.Renderer(width, height)
    mainMN = menu_navigator.MenuNavigator()
    mainIH = input_handler.InputHandler(True, width, height)
    mainGM = game_manager.GameManager()
    mainHM = highscore_manager.HighscoreManager()

    # Abhängigkeiten setzen
    mainCH.setDependencies(mainMN, mainGM)
    mainIH.setDependencies(mainRend, mainGM)
    mainGM.setDependencies(mainRend, mainIH, mainMN, mainCH, mainHM, mainCFG)
    mainRend.setDependencies(mainCH, mainGM, mainIH, mainHM)
    mainMN.setDependencies(mainRend, mainGM, mainHM)

    return mainMN, mainIH


#Verwaltet den Spielstart
class Game:
    def __init__(self, menu_nav, input_handler):
        self.mainMN = menu_nav
        self.mainIH = input_handler

    def main(self):
        self.mainMN.changeState(0)
        self.mainIH.checkForInput()


if __name__ == '__main__':
    #Wenn Fenster groß genug -> ausführen
    if GAME_WIDTH >= 120 and GAME_HEIGHT >= 35:
        mainMN, mainIH = initialize_game(GAME_WIDTH, GAME_HEIGHT)
        g = Game(mainMN, mainIH)
        g.main()

    else:
        print("=" * 60)
        print("-" * 60)
        print(f"Dein Fenster ist aktuell {GAME_WIDTH}x{GAME_HEIGHT} groß.")
        print("Für eine optimale Darstellung wird eine größere Fläche benötigt.")
        print("\n👉 EMPFEHLUNG: 3.Maximiere das Fenster (Vollbild)")
        print("-" * 60)
        check = input(" Fortfahren [J/N]: ")

        while check != "J" and check != "N":
            check = input("Fortfahren [J/N]: ")

        if check == "J":
            # Neue Größe ermitteln
            wind_size = os.get_terminal_size()
            GAME_WIDTH = wind_size.columns
            GAME_HEIGHT = wind_size.lines

            # Spiel starten mit neuen Größen
            mainMN, mainIH = initialize_game(GAME_WIDTH, GAME_HEIGHT)
            g = Game(mainMN, mainIH)
            g.main()
        elif check == "N":
            os.system('cls')
            sys.exit()
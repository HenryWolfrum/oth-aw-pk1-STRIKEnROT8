#Die Hauptdatei welche ausgeführt werden muss um das Spiel zu spielen
import sys

import input_handler
import renderer
import menu_navigator
import game_manager
import collision_handler
import os

# CMD aufräumen und vorbereiten
os.system('cls')  # Bildschirm löschen
os.system('title Typing Game')  # Optional: Fenstertitel setzen

#Globale Hauptvariablen für Skript Objekte
#StartVariablen (Konstanten)

#Spielbereich
wind_size = os.get_terminal_size()
wind_width = wind_size.columns
wind_height = wind_size.lines

GAME_WIDTH = wind_width-2
GAME_HEIGHT = wind_height-2


#Referenzen auf Skripte

mainCH = collision_handler.CollisionHandler(GAME_WIDTH, GAME_HEIGHT)
mainRend = renderer.Renderer(GAME_WIDTH, GAME_HEIGHT)
mainMN = menu_navigator.MenuNavigator()
mainIH = input_handler.InputHandler(True,GAME_WIDTH,GAME_HEIGHT)
mainGM = game_manager.GameManager()


#Abhängigkeiten separat setzen
mainCH.setDependencies(mainMN,mainGM)
mainIH.setDependencies(mainRend,mainGM)
mainGM.setDependencies(mainRend,mainIH,mainMN)
mainRend.setDependencies(mainCH,mainGM,mainIH)
mainMN.setDependencies(mainRend,mainGM)

class Game:

    #Startet die Spiellogik
    def main(self):
        #Startbildschirm
        mainMN.changeState(0)
        #Inputhandler starten
        mainIH.checkForInput()


#Starte Spiel
if __name__ == '__main__':
    g = Game()
    g.main()
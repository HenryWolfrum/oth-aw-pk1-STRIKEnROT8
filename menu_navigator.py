# Verwaltet die Navigation durch das Menu
import os
import sys

class MenuNavigator:

    # 0: StartMenü
    # 1: SpielBeenden
    # 2: StarteSpiel
    # 3: GameOver Screen
    # 4: Highscore Anzeige
    # 5: Highscore Eingabe (Name eingeben)
    state = 0

    mainRend = None
    mainGM = None
    mainHS = None  # HighscoreManager

    def __init__(self):
        pass

    def setDependencies(self, mainRend, mainGM, mainHS=None):
        self.mainRend = mainRend
        self.mainGM = mainGM
        self.mainHS = mainHS

    def changeState(self, Nstate=0):
        self.state = Nstate

        if Nstate == 0:
            # Hauptmenü
            self.mainRend.setScreen(self.state)
        elif Nstate == 1:
            # Spiel beenden
            os.system('cls')
            sys.exit()
        elif Nstate == 2:
            # Spiel starten
            self.mainRend.setScreen(self.state)
            self.mainGM.playGame()
        elif Nstate == 3:
            # Game Over Screen
            self.mainRend.setScreen(self.state)
        elif Nstate == 4:
            # Highscore Anzeige
            self.mainRend.setScreen(self.state)
        elif Nstate == 5:
            # Highscore Name Eingabe
            self.mainRend.setScreen(self.state)
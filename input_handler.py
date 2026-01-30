import msvcrt
import time

from spiel import GAME_WIDTH


#Der InputHandler verwaltet den gesamten Input während der Ausführung des Spiels
class InputHandler:

    running =   True
    shooting = False
    mainRend = None
    mainGM = None
    posXCursor = 0
    posYCursor = 0
    maxDepth = 10
    maxWidth = 50

    def __init__(self,running,maxWidth,maxDepth):
        self.running = running
        self.maxWidth = maxWidth
        self.maxDepth = maxDepth

    def setDependencies(self,mainRend,mainGM):
        self.mainRend = mainRend
        self.mainGM = mainGM

    #Überprüft anhaltend auf Tastaturinput
    def checkForInput(self):
        while self.running:
            if msvcrt.kbhit() and not self.shooting:
                key = msvcrt.getch()
                if key == b'\xe0':  # Pfeiltaste
                    key2 = msvcrt.getch()
                    # Oben
                    if key2 == b'H' and self.mainRend.cursorPosY > 0:
                        self.mainRend.setCursor(-1)
                    # Unten
                    elif key2 == b'P' and self.mainRend.cursorPosY < self.maxDepth - 2:
                        self.mainRend.setCursor(1)
                    # Links
                    elif key2 == b'K':
                        #Nur während des Spielens ausführen
                        if self.mainGM.isPlaying:
                            self.mainGM.rotateCurrentStructure(self.mainGM.ROTATE_CLOCKWISE)
                    # Rechts
                    elif key2 == b'M':
                        if self.mainGM.isPlaying:
                            self.mainGM.rotateCurrentStructure(self.mainGM.ROTATE_COUNTERCLOCKWISE)
                else:
                    # Normale Taste
                    try:
                        char = key.decode('ASCII')
                        self.shooting = True
                        self.mainRend.shootChar(char, self.mainRend.cursorPosY, GAME_WIDTH*5)
                        self.shooting = False

                        # Buffer leeren während Schuss
                        while msvcrt.kbhit():
                            msvcrt.getch()

                    except UnicodeDecodeError:
                        continue

            time.sleep(0.01)

    "REFERENZ:https://chatgpt.com/s/t_6962cdab68b481918d92a83347624317"
    "Kern der Methode KI generiert, selbstständig erweitert."
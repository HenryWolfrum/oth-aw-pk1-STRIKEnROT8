import time
import sys
import math
import ctypes
import os

# Verwaltet alle visuell-bedingten Aufgaben
class Renderer:

    #CMD 120x30 Zeichen (Standard)

    # Abgrenzung Cursor und Spielfeld
    cursorBorderPos = 8
    # Start"btn"
    startBtnPos = (60, 11)
    # Quit"btn
    quitBtnPos = (65,14)

    #Score Anzeige in Runde
    scoreDisplayPos = (60,0)
    roundDisplayPos = (20,0)
    timerDisplayPos = (100,0)

    #Game Over Anzeigen
    gameOverTitlePos = (55,12)
    gameOverMessage1Pos = (55,15)
    gameOverMessage2Pos = (55,18)

    backToMainMenuBtnPos = (58,26)

    structure_center = (60,11)

    cell_width = 4
    cell_spacing = 0

    cursorSymb = '>'
    borderSymb = '|'
    cellSymb = '*'

    startBtnString = "<S T A R T  G A M E>"
    quitBtnString = "<E X I T>"
    gameOverMessageTitleString = "<G A M E - O V E R>"
    gameOverMessageMainString1 = "Deine erreichte Punktzahl: "
    gameOverMessageMainString2 = "Deine erreichte Runde:"

    scoreDisplayString = "SCORE: "
    roundDisplayString = "ROUND: "
    timerDisplayString = "TIMER: "

    backToMainMenuBtnString = "<E X I T>"


    cursorPosY = 0
    cursorPosX = 0

    gameWidth = 0
    gameHeight = 0

    mainCH = None
    mainGM = None
    mainIH=  None

    # Windows STDOUT Handle
    STD_OUTPUT_HANDLE = -11

    def __init__(self, gameWidth, gameHeight):

        self.gameWidth = gameWidth
        self.gameHeight = gameHeight

    #Wird aufgerufen nachdem in spiel.py alle Skript Instanzen geladen wurden
    def setDependencies(self,mainCH,mainGM,mainIH):
        self.mainCH = mainCH
        self.mainGM = mainGM
        self.mainIH =mainIH


    def setScreen(self, type=0):
        #Screen auf Default setzen (Cursor und Border)
        self.refreshScreen()
        # Start Screen
        if type == 0:
            #Menü-Btn
            self.draw_at(self.startBtnPos[0], self.startBtnPos[1], self.startBtnString)
            self.draw_at(self.quitBtnPos[0], self.quitBtnPos[1], self.quitBtnString)

            #Collision Detection für Menü-Btn
            self.mainCH.setCollisionDetection(self.startBtnPos[0],self.startBtnPos[1],self.mainCH.START_VALUE)
            self.mainCH.setCollisionDetection(self.quitBtnPos[0],self.quitBtnPos[1],self.mainCH.QUIT_VALUE)

        #elif type==1 entspricht EXIT Game also kein Screen nötig

        # Spielscreen
        elif type==2:
            #Scoredisplay
            self.draw_at(self.scoreDisplayPos[0], self.scoreDisplayPos[1], self.scoreDisplayString)
            #Rundendisplay
            self.draw_at(self.roundDisplayPos[0], self.roundDisplayPos[1], self.roundDisplayString)
            #Timerdisplay
            self.draw_at(self.timerDisplayPos[0], self.timerDisplayPos[1], self.timerDisplayString)

            #Exit Btn
            self.draw_at(self.backToMainMenuBtnPos[0], self.backToMainMenuBtnPos[1], self.backToMainMenuBtnString)
            self.mainCH.setCollisionDetection(self.backToMainMenuBtnPos[0],self.backToMainMenuBtnPos[1],self.mainCH.BACK_TO_MAIN_MENU_VALUE)

        #GameOverscreen
        elif type==3:
            #GameOverText
            self.draw_at(self.gameOverTitlePos[0],self.gameOverTitlePos[1],self.gameOverMessageTitleString)
            self.draw_at(self.gameOverMessage1Pos[0],self.gameOverMessage1Pos[1],self.gameOverMessageMainString1)
            self.draw_at(self.gameOverMessage2Pos[0],self.gameOverMessage2Pos[1],self.gameOverMessageMainString2)


    def refreshScreen(self):
        os.system("cls")

        #Kollisionen clearen
        self.mainCH.removeAllCollisionDetection()

        # Border zeichnen
        for row in range(self.gameHeight):
            self.draw_at(self.cursorBorderPos, row, self.borderSymb)

        # Cursor setzen
        self.draw_at(self.cursorPosX, self.cursorPosY, self.cursorSymb)

    # Versetzt den cursor um dy nach unten/oben (wenn dy<0)
    def setCursor(self, dy):
        # alten Cursor löschen
        self.draw_at(self.cursorPosX, self.cursorPosY, " ")

        # hoch = -1 , runter = 1
        self.cursorPosY += dy

        # neuen Cursor setzen
        self.draw_at(self.cursorPosX, self.cursorPosY, self.cursorSymb)

    # Animiert das Verschießen eines chars
    def shootChar(self, c, row, dist=0):
        start = self.cursorBorderPos + 1
        schweif = '->--->->->'

        for x in range(start, start + dist):
            # Char zeichnen
            self.draw_at(x, row, c)

            # Collision detection
            collision = False
            if self.mainCH.collision_grid[x + 1][row] != 0:
                collision = True
            else:
                # Schweif zeichnen (aber nicht über die Border)
                schweif_start = max(x - len(schweif), start)
                if x > start:
                    self.draw_at(schweif_start, row, schweif[-(x - schweif_start):])

            time.sleep(0.001)

            # Alles löschen für nächsten Frame (aber nicht die Border)
            loesch_start = max(x - len(schweif), start)
            loesch_laenge = x - loesch_start + 1
            self.draw_at(loesch_start, row, " " * loesch_laenge)

            # Bei Kollision abbrechen (nach dem Löschen!)
            if collision:
                self.mainCH.executeCollision(x + 1, row, c)
                break

        # Finales Aufräumen (aber nicht die Border)
        final_start = max(start + dist - len(schweif) - 1, start)
        final_laenge = start + dist - final_start
        self.draw_at(final_start, row, " " * final_laenge)


    def draw_at(self, x: int, y: int, text: str):
        """
        Zeichnet 'text' an Position (x, y) in der CMD,
        ohne den restlichen Inhalt zu verschieben.

        x = Spalte (0-basiert)
        y = Zeile   (0-basiert)
        """
        handle = ctypes.windll.kernel32.GetStdHandle(self.STD_OUTPUT_HANDLE)
        pos = COORD(x, y)
        ctypes.windll.kernel32.SetConsoleCursorPosition(handle, pos)

        sys.stdout.write(text)
        sys.stdout.flush()
    # REFERENZ: https://chatgpt.com/s/t_693dd7dd3ce88191b0941f0b88fa1484


    def drawStructure(self,Vmatrix):

        self.refreshScreen()

        self.setScreen(2)
        self.updateDisplay("Score",self.mainGM.score)
        self.updateDisplay("Round",self.mainGM.round)
        self.updateDisplay("Timer",self.mainGM.Timer.current_time)

        for x in range(len(Vmatrix)):
            for y in range(len(Vmatrix[x])):
                if Vmatrix[x][y]!=self.mainGM.currentStructure.EMPTY_VALUE:
                    self.drawCell(x,y,Vmatrix[x][y])

    def drawCell(self, x, y, v):
        # Abstand zwischen Zellmittelpunkten
        cell_distance = self.cell_width + self.cell_spacing

        cellX = self.structure_center[0] + (x - 1) * cell_distance
        cellY = self.structure_center[1] + (y - 1) * cell_distance

        # Rahmen der Zelle
        half_size = self.cell_width // 2
        startDrawX = cellX - half_size
        endDrawX = cellX + half_size

        startDrawY = cellY - half_size
        endDrawY = cellY + half_size

        # Zeichnen der Zelle
        for dx in range(startDrawX, endDrawX + 1):
            for dy in range(startDrawY, endDrawY + 1):
                # Nur Rand zeichnen
                if dx == startDrawX or dx == endDrawX or dy == startDrawY or dy == endDrawY:
                    self.draw_at(dx, dy, self.cellSymb)

                # Kollisionen setzen
                self.mainCH.setCollisionDetection(dx, dy, ((x, y), str(v)))

        # Der Wert der Zelle
        self.draw_at(cellX, cellY, str(v))

    def updateDisplay(self, display, Nvalue):
        # Bestimme Position und Label
        if display == "Score":
            pos = self.scoreDisplayPos
            label = self.scoreDisplayString
        elif display == "Round":
            pos = self.roundDisplayPos
            label = self.roundDisplayString
        elif display == "Timer":
            pos = self.timerDisplayPos
            label = self.timerDisplayString
        else:
            return

        # Alte Werte mit Leerzeichen überschreiben (max 10 Zeichen sollten reichen)
        self.draw_at(pos[0] + len(label), pos[1], "          ")
        # Neuen Wert schreiben
        self.draw_at(pos[0] + len(label), pos[1], str(Nvalue))

class COORD(ctypes.Structure):
    _fields_ = [("X", ctypes.c_short),
                ("Y", ctypes.c_short)]
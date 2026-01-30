import time
import sys
import ctypes
import os
import msvcrt
import re
import threading


# Verwaltet alle visuell-bedingten Aufgaben
class Renderer:
    # Dynamische Positionierung basierend auf Bildschirmgröße

    gameWidth = 0
    gameHeight = 0

    # Lock für Thread-Safety beim Zeichnen
    _draw_lock = threading.Lock()
    "REFERENZ:https://claude.ai/public/artifacts/0b9eaa6f-c8d0-4e49-a47b-a2f34747b5d7"

    # Diese werden in __init__ berechnet
    cursorBorderPos = 0
    logoPos = (0, 0)  # Logo-Position (x, y)
    startBtnPos = (0, 0)
    highscoreBtnPos = (0, 0)
    quitBtnPos = (0, 0)
    scoreDisplayPos = (0, 0)
    roundDisplayPos = (0, 0)
    timerDisplayPos = (0, 0)
    authorCreditPos = (0, 0)
    gameOverTitlePos = (0, 0)
    gameOverMessage1Pos = (0, 0)
    gameOverMessage2Pos = (0, 0)
    gameOverHighscorePromptPos = (0, 0)
    backToMainMenuBtnPos = (0, 0)
    highscoreTitlePos = (0, 0)
    highscoreListStartPos = (0, 0)
    highscoreBackBtnPos = (0, 0)
    nameInputTitlePos = (0, 0)
    nameInputPromptPos = (0, 0)
    nameInputFieldPos = (0, 0)
    nameInputConfirmPos = (0, 0)
    structure_center = (0, 0)

    # Zell-Design Werte
    cell_inner_padding_x = 2
    cell_inner_padding_y = 1
    cell_spacing_x = 2
    cell_spacing_y = 1
    cell_border_symb = '#'

    # Symbole
    cursorSymb = '►'
    borderSymb = '║'

    startBtnString = "[ S T A R T   G A M E ]"
    quitBtnString = "[ E X I T ]"
    highscoreBtnString = "[ H I G H S C O R E S ]"
    gameOverMessageTitleString = "╔═╗ G A M E   O V E R ╔═╗"
    gameOverMessageMainString1 = "Punktzahl: "
    gameOverMessageMainString2 = "Runde: "
    gameOverHighscorePromptString = "★★★ HIGHSCORE! ENTER = Speichern | ESC = Überspringen ★★★"

    scoreDisplayString = "◆ SCORE "
    roundDisplayString = "◇ ROUND "
    timerDisplayString = "⏱ TIME "

    authorCreditString = "© HENRY WOLFRUM"

    backToMainMenuBtnString = "[ E X I T ]"
    highscoreTitleString = "╔═╗ H I G H S C O R E S ╔═╗"
    highscoreBackBtnString = "[ Z U R Ü C K ]"

    nameInputTitleString = "★★★ G L Ü C K W U N S C H ! ★★★"
    nameInputPromptString = "Gib deinen Namen ein (max. 15 Zeichen):"
    nameInputConfirmString = "ENTER = Bestätigen"

    comboDisplayString = "🔥 COMBO ×"

    cellActivatedColor = "\033[94m"
    asniResetColor = "\033[0m"

    cursorPosY = 0
    cursorPosX = 0

    mainCH = None
    mainGM = None
    mainIH = None
    mainHS = None

    STD_OUTPUT_HANDLE = -11

    def __init__(self, gameWidth, gameHeight):
        self.gameWidth = gameWidth
        self.gameHeight = gameHeight

        center_x = gameWidth // 2
        center_y = gameHeight // 2

        # Cursor-Border links
        self.cursorBorderPos = int(gameWidth * 0.2)

        self.cursorPosY = 3

        # Logo-Position
        self.logoPos = ((gameWidth - 50) // 2, 5)

        # Struktur in der Mitte
        remaining_width = gameWidth - self.cursorBorderPos
        self.structure_center = (self.cursorBorderPos + remaining_width // 2, center_y)

        # Menü-Buttons
        btn_x = int(gameWidth * 0.7)
        self.startBtnPos = (btn_x, center_y - 3 + 3)
        self.highscoreBtnPos = (btn_x, center_y + 3)
        self.quitBtnPos = (btn_x, center_y + 3 + 3)

        # Displays
        self.roundDisplayPos = (self.cursorBorderPos + 5, 1)
        self.scoreDisplayPos = (center_x, 1)
        self.timerDisplayPos = (gameWidth - 20, 1)

        # Game Over
        self.gameOverTitlePos = (center_x - 13, center_y - 5)
        self.gameOverMessage1Pos = (center_x - 15, center_y - 2)
        self.gameOverMessage2Pos = (center_x - 15, center_y)
        self.gameOverHighscorePromptPos = (center_x - 35, center_y + 3)

        # Exit-Button
        self.backToMainMenuBtnPos = (center_x - 6, gameHeight - 3)

        # Highscore-Screen
        self.highscoreTitlePos = (center_x - 12, 3)
        self.highscoreListStartPos = (int(gameWidth * 0.25), 6)
        self.highscoreBackBtnPos = (center_x - 7, gameHeight - 3)

        # Name-Eingabe
        self.nameInputTitlePos = (center_x - 15, center_y - 5)
        self.nameInputPromptPos = (center_x - 20, center_y - 2)
        self.nameInputFieldPos = (center_x - 8, center_y)
        self.nameInputConfirmPos = (center_x - 10, center_y + 3)

        self._grid_origin_x = self.structure_center[0]
        self._grid_origin_y = self.structure_center[1]

        # Kombo Anzeige
        self.comboDisplayPos = (center_x - 5, 5)

        # Author Credit
        self.authorCreditPos = (0, 1)

    def setDependencies(self, mainCH, mainGM, mainIH, mainHS=None):
        self.mainCH = mainCH
        self.mainGM = mainGM
        self.mainIH = mainIH
        self.mainHS = mainHS

    def setScreen(self, type=0):
        with self._draw_lock:
            "REFERENZ:https://claude.ai/public/artifacts/0b9eaa6f-c8d0-4e49-a47b-a2f34747b5d7"
            "Threading-Logik KI generiert"
            self.refreshScreen()

            # Start Screen
            if type == 0:
                # Logo zeichnen
                self.draw_logo()

                self.draw_at(self.startBtnPos[0], self.startBtnPos[1], self.startBtnString)
                self.draw_at(self.quitBtnPos[0], self.quitBtnPos[1], self.quitBtnString)
                self.draw_at(self.highscoreBtnPos[0], self.highscoreBtnPos[1], self.highscoreBtnString)

                self.mainCH.setCollisionDetection(self.startBtnPos[0], self.startBtnPos[1], self.mainCH.START_VALUE)
                self.mainCH.setCollisionDetection(self.quitBtnPos[0], self.quitBtnPos[1], self.mainCH.QUIT_VALUE)
                self.mainCH.setCollisionDetection(self.highscoreBtnPos[0], self.highscoreBtnPos[1],
                                                  self.mainCH.HIGHSCORE_VALUE)

            # Spielscreen
            elif type == 2:
                self.draw_at(self.scoreDisplayPos[0], self.scoreDisplayPos[1], self.scoreDisplayString)
                self.draw_at(self.roundDisplayPos[0], self.roundDisplayPos[1], self.roundDisplayString)
                self.draw_at(self.timerDisplayPos[0], self.timerDisplayPos[1], self.timerDisplayString)

                self.draw_at(self.backToMainMenuBtnPos[0], self.backToMainMenuBtnPos[1], self.backToMainMenuBtnString)
                self.mainCH.setCollisionDetection(self.backToMainMenuBtnPos[0], self.backToMainMenuBtnPos[1],
                                                  self.mainCH.BACK_TO_MAIN_MENU_VALUE)

            # GameOverscreen
            elif type == 3:
                self.draw_at(self.gameOverTitlePos[0], self.gameOverTitlePos[1], self.gameOverMessageTitleString)
                self.draw_at(self.gameOverMessage1Pos[0], self.gameOverMessage1Pos[1],
                             self.gameOverMessageMainString1 + str(self.mainGM.score))
                self.draw_at(self.gameOverMessage2Pos[0], self.gameOverMessage2Pos[1],
                             self.gameOverMessageMainString2 + str(self.mainGM.round))

                if self.mainHS and self.mainHS.is_highscore(self.mainGM.score):
                    self.draw_at(self.gameOverHighscorePromptPos[0], self.gameOverHighscorePromptPos[1],
                                 self.gameOverHighscorePromptString)

            # Highscore Anzeige Screen
            elif type == 4:
                self.draw_at(self.highscoreTitlePos[0], self.highscoreTitlePos[1], self.highscoreTitleString)

                if self.mainHS:
                    formatted_scores = self.mainHS.get_formatted_highscores()
                    for i, score_line in enumerate(formatted_scores):
                        self.draw_at(self.highscoreListStartPos[0],
                                     self.highscoreListStartPos[1] + i * 2,  # mehr Abstand
                                     score_line)

                self.draw_at(self.highscoreBackBtnPos[0], self.highscoreBackBtnPos[1], self.highscoreBackBtnString)
                self.mainCH.setCollisionDetection(self.highscoreBackBtnPos[0], self.highscoreBackBtnPos[1],
                                                  self.mainCH.BACK_TO_MAIN_MENU_VALUE)

            # Highscore Name Eingabe Screen
            elif type == 5:
                self.draw_at(self.nameInputTitlePos[0], self.nameInputTitlePos[1], self.nameInputTitleString)
                self.draw_at(self.nameInputPromptPos[0], self.nameInputPromptPos[1], self.nameInputPromptString)
                self.draw_at(self.nameInputConfirmPos[0], self.nameInputConfirmPos[1], self.nameInputConfirmString)

                self.draw_at(self.nameInputFieldPos[0] - 2, self.nameInputFieldPos[1], "[")
                self.draw_at(self.nameInputFieldPos[0] + 17, self.nameInputFieldPos[1], "]")

    def refreshScreen(self):
        # NICHT mit Lock - wird nur von Funktionen aufgerufen, die bereits locked sind
        os.system("cls")
        self.mainCH.removeAllCollisionDetection()

        # Horizontale Trennlinie unter den Displays (Zeile 2)
        self.draw_at(0, 2, "═" * self.gameWidth)

        # Vertikale Border (doppelte Linie) - startet bei Zeile 3 (unter den Displays)
        for row in range(3, self.gameHeight):
            self.draw_at(self.cursorBorderPos, row, self.borderSymb)

        # Cursor
        self.draw_at(self.cursorPosX, self.cursorPosY, self.cursorSymb)

        # Author Credit
        self.draw_at(self.authorCreditPos[0], self.authorCreditPos[1], self.authorCreditString)

    def setCursor(self, dy):
        with self._draw_lock:
            "REFERENZ:https://claude.ai/public/artifacts/0b9eaa6f-c8d0-4e49-a47b-a2f34747b5d7"
            "Threading-Logik KI generiert"
            # Alte Position löschen
            self.draw_at(self.cursorPosX, self.cursorPosY, " ")

            # Neue Position berechnen mit Begrenzung
            new_y = self.cursorPosY + dy

            # Cursor darf nur zwischen Zeile 3 und gameHeight - 1 bewegen
            if 3 <= new_y < self.gameHeight:
                self.cursorPosY = new_y

            # Neuen Cursor setzen
            self.draw_at(self.cursorPosX, self.cursorPosY, self.cursorSymb)

    def shootChar(self, c, row, dist=0):
        with self._draw_lock:
            start = self.cursorBorderPos + 1
            schweif = '═►══►═'

            # Sichere Distanz berechnen
            try:
                grid_width = len(self.mainCH.collision_grid)
                grid_height = len(self.mainCH.collision_grid[0]) if grid_width > 0 else 0
                max_dist = min(dist, grid_width - start - 2)
            except:
                max_dist = min(dist, self.gameWidth - start - 10)  # Fallback

            collision = False
            collision_x = 0

            for x in range(start, start + max_dist):
                try:
                    self.draw_at(x, row, c)

                    # Kollisionsprüfung mit Exception handling
                    if self.mainCH.collision_grid[x + 1][row] != 0:
                        collision = True
                        collision_x = x
                    else:
                        schweif_start = max(x - len(schweif), start)
                        if x > start:
                            self.draw_at(schweif_start, row, schweif[-(x - schweif_start):])

                    time.sleep(0.001)

                    loesch_start = max(x - len(schweif), start)
                    loesch_laenge = x - loesch_start + 1
                    self.draw_at(loesch_start, row, " " * loesch_laenge)

                    if collision:
                        break

                except (IndexError, KeyError):
                    # Grid-Ende erreicht
                    break

            # Cleanup
            try:
                final_start = max(start + max_dist - len(schweif) - 1, start)
                final_laenge = start + max_dist - final_start
                self.draw_at(final_start, row, " " * final_laenge)
            except:
                pass

        # executeCollision mit Safety check
        if collision:
            try:
                self.mainCH.executeCollision(collision_x + 1, row, c)
            except (IndexError, KeyError):
                pass

    def draw_at(self, x: int, y: int, text: str):

        if x < 0 or y < 0 or x >= self.gameWidth or y >= self.gameHeight:
            return

        try:
            handle = ctypes.windll.kernel32.GetStdHandle(self.STD_OUTPUT_HANDLE)
            pos = COORD(x, y)
            ctypes.windll.kernel32.SetConsoleCursorPosition(handle, pos)
            sys.stdout.write(text)
            sys.stdout.flush()
        except:
            # Fehler beim Zeichnen ignorieren (z.B. außerhalb des Bildschirms)
            pass
        "REFERENZ:https://claude.ai/public/artifacts/0b9eaa6f-c8d0-4e49-a47b-a2f34747b5d7"
        "Fehlerhandhabung KI generiert"

    "REFERENZ:https://chatgpt.com/s/t_6962d00a4294819199ecad2bdbf14b91"
    "draw_at Logik KI generiert"

    def _cell_total_width(self):
        return 1 + 2 * self.cell_inner_padding_x + 2

    def _cell_total_height(self):
        return 1 + 2 * self.cell_inner_padding_y + 2

    def drawStructure(self, Vmatrix):
        with self._draw_lock:
            "REFERENZ:https://claude.ai/public/artifacts/0b9eaa6f-c8d0-4e49-a47b-a2f34747b5d7"
            self.refreshScreen()

            # Spielscreen-Elemente zeichnen
            self.draw_at(self.scoreDisplayPos[0], self.scoreDisplayPos[1], self.scoreDisplayString)
            self.draw_at(self.roundDisplayPos[0], self.roundDisplayPos[1], self.roundDisplayString)
            self.draw_at(self.timerDisplayPos[0], self.timerDisplayPos[1], self.timerDisplayString)
            self.draw_at(self.backToMainMenuBtnPos[0], self.backToMainMenuBtnPos[1], self.backToMainMenuBtnString)
            self.mainCH.setCollisionDetection(self.backToMainMenuBtnPos[0], self.backToMainMenuBtnPos[1],
                                              self.mainCH.BACK_TO_MAIN_MENU_VALUE)

            # Displays aktualisieren (ohne Lock, da wir bereits im Lock sind)
            self._updateDisplay_unlocked("Score", self.mainGM.score)
            self._updateDisplay_unlocked("Round", self.mainGM.round)
            self._updateDisplay_unlocked("Timer", self.mainGM.Timer.current_time)
            self._updateDisplay_unlocked("Combo", self.mainGM.combo_multiplier)

            cell_distance_x = self._cell_total_width() + self.cell_spacing_x
            cell_distance_y = self._cell_total_height() + self.cell_spacing_y

            grid_w = len(Vmatrix)
            grid_h = len(Vmatrix[0]) if grid_w > 0 else 0

            origin_x = self.structure_center[0] - ((grid_w - 1) * cell_distance_x) // 2
            origin_y = self.structure_center[1] - ((grid_h - 1) * cell_distance_y) // 2

            self._grid_origin_x = origin_x
            self._grid_origin_y = origin_y

            for x in range(len(Vmatrix)):
                for y in range(len(Vmatrix[x])):
                    if (Vmatrix[x][y])[0] != self.mainGM.EMPTY_VALUE:
                        self.drawCell(x, y, (Vmatrix[x][y])[0], (Vmatrix[x][y])[1])

    def drawCell(self, x, y, v, t):
        # KEIN Lock - wird von drawStructure aufgerufen, das bereits locked ist
        cell_distance_x = self._cell_total_width() + self.cell_spacing_x
        cell_distance_y = self._cell_total_height() + self.cell_spacing_y

        cellX = int(self._grid_origin_x + x * cell_distance_x)
        cellY = int(self._grid_origin_y + y * cell_distance_y)

        # Prüfe ob es ein Infinity-Wert mit ANSI-Codes ist
        v_str = str(v)

        # ANSI-Codes entfernen
        plain = re.sub(r'\x1b\[[0-9;]*m', '', v_str)

        # Nur das sichtbare Zeichen
        s = plain[0]

        w = self._cell_total_width()
        h = self._cell_total_height()

        # Farbe holen
        border_color = self.getColorForType(t)
        reset = "\033[0m"

        # Rahmen zeichnen
        border_line = border_color + self.cell_border_symb * w + reset
        self.draw_at(cellX, cellY, border_line)
        self.draw_at(cellX, cellY + h - 1, border_line)

        # Seiten zeichnen
        for row in range(1, h - 1):
            self.draw_at(cellX, cellY + row, border_color + self.cell_border_symb + reset + " " * (
                        w - 2) + border_color + self.cell_border_symb + reset)

        value_x = cellX + 1 + self.cell_inner_padding_x
        value_y = cellY + 1 + self.cell_inner_padding_y

        # Wenn es eine verkettete Zelle ist und sie aktiviert ist
        if t == 3:
            # Prüfe ob aktiviert
            is_activated = False
            for i in range(len(self.mainGM.chainedBlocks)):
                pos, activated = self.mainGM.chainedBlocks[i]
                if pos == (x, y) and activated:
                    is_activated = True
                    break

            if is_activated:
                self.draw_at(value_x, value_y, self.cellActivatedColor + s + self.asniResetColor)
            else:
                self.draw_at(value_x, value_y, s)

        elif t == 4:
            neededDir = 0
            for i in range(len(self.mainGM.RotationBlocks)):
                if self.mainGM.RotationBlocks[i][0] == (x, y):
                    neededDir = self.mainGM.RotationBlocks[i][1]
                    break

            #Liegt die richtige Rotation vor
            if neededDir == self.mainGM.currentRotation:
                self.draw_at(value_x, value_y, self.cellActivatedColor + s + self.asniResetColor)
            else:
                self.draw_at(value_x, value_y, s)

        else:
            # Zeichnet den Wert der Zelle
            self.draw_at(value_x, value_y, s)

        # Kollisionen setzen am Rand
        for dy in range(h):
            for dx in range(w):
                if (dy == 0 or dy == h - 1 or dx == 0 or dx == w - 1 or (
                        dx == 1 + self.cell_inner_padding_x and dy == 1 + self.cell_inner_padding_y)):
                    self.mainCH.setCollisionDetection(cellX + dx, cellY + dy, ((x, y), v))

    def getColorForType(self, t):

        if t == 0 or t == 1:
            return "\033[97m"  # Weiß
        elif t == 2:
            return "\033[35m"  # Lila
        elif t == 3:
            return "\033[92m"  # Grün
        elif t == 4:
            return "\033[93m"  # Gelb-Orange
        else:
            return "\033[97m"  # Weiß

    def updateDisplay(self, display, Nvalue):
        # KEIN Lock - wird meist von drawStructure aufgerufen
        # Aber Timer-Updates kommen von einem anderen Thread!
        # Deshalb doch Lock für einzelne Updates
        with self._draw_lock:

            self._updateDisplay_unlocked(display, Nvalue)

    "REFERENZ:https://claude.ai/public/artifacts/0b9eaa6f-c8d0-4e49-a47b-a2f34747b5d7"
    "Threading-Logik KI generiert"

    def _updateDisplay_unlocked(self, display, Nvalue):
        # Interne Version ohne Lock - für Aufrufe die bereits im Lock sind

        if display == "Score":
            pos = self.scoreDisplayPos
            label = self.scoreDisplayString
        elif display == "Combo":
            pos = self.comboDisplayPos
            label = self.comboDisplayString

            # Wenn Combo 1 ist nichts anzeigen
            if Nvalue <= 1:
                # Löschen
                self.draw_at(pos[0], pos[1], " " * 35)
                return

            # Goldene Farbe für die Combo
            color = "\033[93m"
            self.draw_at(pos[0], pos[1], f"{color}{label}{Nvalue}{self.asniResetColor}  ")
            return
        elif display == "Round":
            pos = self.roundDisplayPos
            label = self.roundDisplayString
        elif display == "Timer":
            pos = self.timerDisplayPos
            label = self.timerDisplayString
        else:
            return

        self.draw_at(pos[0] + len(label), pos[1], "          ")
        self.draw_at(pos[0] + len(label), pos[1], str(Nvalue))

    "REFERENZ:https://claude.ai/public/artifacts/0b9eaa6f-c8d0-4e49-a47b-a2f34747b5d7"
    "Threading-Logik KI generiert"

    def get_name_input(self):
        name = ""
        max_length = self.mainHS.MAX_NAME_LENGTH if self.mainHS else 15

        while True:
            with self._draw_lock:
                "REFERENZ:https://claude.ai/public/artifacts/0b9eaa6f-c8d0-4e49-a47b-a2f34747b5d7"
                "Threading-Logik KI generiert"
                display_name = name + "_" * (max_length - len(name))
                self.draw_at(self.nameInputFieldPos[0], self.nameInputFieldPos[1], display_name)

            if msvcrt.kbhit():
                key = msvcrt.getch()

                if key == b'\r':
                    if len(name) > 0:
                        return name
                    else:
                        continue

                elif key == b'\x1b':
                    return None

                elif key == b'\x08':
                    if len(name) > 0:
                        name = name[:-1]

                else:
                    try:
                        char = key.decode('ASCII')
                        if char.isprintable() and len(name) < max_length:
                            name += char
                    except UnicodeDecodeError:
                        continue

            time.sleep(0.05)

    def draw_logo(self):
        # KEIN Lock - wird von setScreen aufgerufen, das bereits locked ist
        logo = [
            "\033[94m ██████╗\033[96m████████╗\033[36m██████╗ \033[96m██╗\033[94m██╗  ██╗\033[97m███████╗\033[0m",
            "\033[94m ██╔════╝\033[96m╚══██╔══╝\033[36m██╔══██╗\033[96m██║\033[94m██║ ██╔╝\033[97m██╔════╝\033[0m",
            "\033[94m ███████╗\033[96m   ██║   \033[36m██████╔╝\033[96m██║\033[94m█████╔╝ \033[97m█████╗  \033[0m",
            "\033[94m ╚════██║\033[96m   ██║   \033[36m██╔══██╗\033[96m██║\033[94m██╔═██╗ \033[97m██╔══╝  \033[0m",
            "\033[94m ███████║\033[96m   ██║   \033[36m██║  ██║\033[96m██║\033[94m██║  ██╗\033[97m███████╗\033[0m",
            "\033[94m ╚══════╝\033[96m   ╚═╝   \033[36m╚═╝  ╚═╝\033[96m╚═╝\033[94m╚═╝  ╚═╝\033[97m╚══════╝\033[0m",
            "                         \033[97m&\033[0m                      ",
            "\033[94m ██████╗  \033[96m ██████╗ \033[36m████████╗\033[91m █████╗ \033[0m",
            "\033[94m ██╔══██╗\033[96m██╔═████╗\033[36m╚══██╔══╝\033[31m██╔══██╗\033[0m",
            "\033[94m ██████╔╝\033[96m██║██╔██║\033[36m   ██║   \033[91m╚█████╔╝\033[0m",
            "\033[94m ██╔══██╗\033[96m████╔╝██║\033[36m   ██║   \033[31m██╔══██╗\033[0m",
            "\033[94m ██║  ██║\033[96m╚██████╔╝\033[36m   ██║   \033[91m╚█████╔╝\033[0m",
            "\033[94m ╚═╝  ╚═╝\033[96m ╚═════╝ \033[36m   ╚═╝   \033[97m ╚════╝ \033[0m"
        ]
        "REFERENZ:https://claude.ai/public/artifacts/71c28d00-fa55-4f29-8d4b-29d016a97294"
        "Desing-Idee KI generiert (Variante 1)"
        for i, line in enumerate(logo):
            self.draw_at(self.logoPos[0], self.logoPos[1] + i, line)


class COORD(ctypes.Structure):
    _fields_ = [("X", ctypes.c_short),
                ("Y", ctypes.c_short)]


"REFERENZ:https://chatgpt.com/s/t_6962d00a4294819199ecad2bdbf14b91"
"draw_at Logik KI generiert"
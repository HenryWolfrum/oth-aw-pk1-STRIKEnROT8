# Verwaltet alles bezüglich Game-Mechanik
import timer
import structure
import random
import time
import msvcrt


class GameManager:
    MAX_STRUCTURE_SIZE_X = 5
    MAX_STRUCTURE_SIZE_Y = 5

    ROTATE_CLOCKWISE = 1
    ROTATE_COUNTERCLOCKWISE = 0

    START_TIME = 10

    NEW_ROUND_TIME_BONUS = 20

    INFINITY_VALUE = f"\033[35m{"∞"}\033[0m"

    ALPHABET = ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u",
                "v", "w", "x", "y", "z"]

    round = 0
    score = 0

    Timer = None

    mainRend = None
    mainIH = None
    mainMN = None

    currentStructure = None

    isPlaying = False



    def init(self):
        pass

    def setDependencies(self, mainRend, mainIH, mainMN):
        self.mainRend = mainRend
        self.mainIH = mainIH
        self.mainMN = mainMN

    def playGame(self):
        self.isPlaying = True
        self.round = 0
        self.score = 0

        self.Timer = timer.Timer(self.START_TIME, self.mainRend, self)
        self.Timer.startTimer()

        self.generateNewRound()

    def generateNewRound(self):
        # Rundencounter erhöhen
        self.round += 1

        # Wenn nicht erste Runde, Zeit hinzufügen
        if self.round != 1:
            self.Timer.addTimer(self.NEW_ROUND_TIME_BONUS)

        self.currentStructure = structure.Structure(self.MAX_STRUCTURE_SIZE_X, self.MAX_STRUCTURE_SIZE_Y)

        self.currentStructure.Vmatrix = self.generateNewStructure(4)

        self.mainRend.drawStructure(self.currentStructure.Vmatrix)

    def generateNewStructure(self, complexity=0):

        generated_matrix = []

        # Einfachste Komplexitätsstufe (3x3 nur Zahlen)
        if complexity == 1:
            for x in range(0, 3):
                generated_matrix.append([])
                for y in range(0, 3):
                    generated_matrix[x].append(random.randint(1, 9))

        # Komplexitätsniveau 2 (Zahlen Buchstaben Mix)
        if complexity == 2:
            for x in range(0, 3):
                generated_matrix.append([])
                for y in range(0, 3):
                    r = random.randint(1, 3)
                    if r == 1:
                        generated_matrix[x].append(random.randint(1, 9))
                    else:
                        c = random.randint(0, 25)
                        generated_matrix[x].append(self.ALPHABET[c])
        # Komplexitätsniveau 3 (unzerstörbare Blöcke)
        if complexity == 3:
            for x in range(0, 3):
                generated_matrix.append([])
                for y in range(0, 3):
                    r = random.randint(1, 3)
                    if r == 1:
                        if self.checkCellsForSolvability(x, y, generated_matrix):
                            generated_matrix[x].append(self.INFINITY_VALUE)
                        else:
                            c = random.randint(0, 25)
                            generated_matrix[x].append(self.ALPHABET[c])
                    else:
                        c = random.randint(0, 25)
                        generated_matrix[x].append(self.ALPHABET[c])

        if complexity == 4:
            for x in range(0, 4):
                generated_matrix.append([])
                for y in range(0, 4):
                    r = random.randint(1, 3)
                    if r == 1:
                        generated_matrix[x].append(random.randint(1, 9))
                    elif r == 2:
                        c = random.randint(0, 25)
                        generated_matrix[x].append(self.ALPHABET[c])
                    else:
                        if self.checkCellsForSolvability(x, y, generated_matrix):
                            generated_matrix[x].append(self.INFINITY_VALUE)
                        else:
                            c = random.randint(0, 25)
                            generated_matrix[x].append(self.ALPHABET[c])

        return generated_matrix

    def checkCellsForSolvability(self, x, y, matrix):
        # Sammle alle betroffenen Zellen in jede Richtung
        affected_cells = []

        # Nach links (x verringern)
        for i in range(x - 1, -1, -1):
            if i < len(matrix) and y < len(matrix[i]):
                if matrix[i][y] == self.currentStructure.EMPTY_VALUE or matrix[i][y] == self.INFINITY_VALUE:
                    break
                affected_cells.append((i, y))
            else:
                break

        # Nach rechts (x erhöhen)
        for i in range(x + 1, len(matrix)):
            if y < len(matrix[i]):
                if matrix[i][y] == self.currentStructure.EMPTY_VALUE or matrix[i][y] == self.INFINITY_VALUE:
                    break
                affected_cells.append((i, y))
            else:
                break

        # Nach oben (y verringern)
        if x < len(matrix):
            for i in range(y - 1, -1, -1):
                if i < len(matrix[x]):
                    if matrix[x][i] == self.currentStructure.EMPTY_VALUE or matrix[x][i] == self.INFINITY_VALUE:
                        break
                    affected_cells.append((x, i))
                else:
                    break

        # Nach unten (y erhöhen)
        if x < len(matrix):
            for i in range(y + 1, len(matrix[x])):
                if matrix[x][i] == self.currentStructure.EMPTY_VALUE or matrix[x][i] == self.INFINITY_VALUE:
                    break
                affected_cells.append((x, i))

        # Prüfe jede betroffene Zelle
        for nx, ny in affected_cells:
            # Zähle wie viele Richtungen für diese Zelle blockiert wären (inklusive neuem Block)
            if self.countUndestroyableNeighborCells(nx, ny, matrix) > 2:
                return False

        return True

    def countUndestroyableNeighborCells(self, x, y, matrix):
        undestroyableDir = 0

        # Nach links
        for i in range(0, x):
            if len(matrix[i]) > y and matrix[i][y] == self.INFINITY_VALUE:
                undestroyableDir += 1
                break

        # Nach rechts
        for i in range(x + 1, len(matrix)):
            if len(matrix[i]) > y and matrix[i][y] == self.INFINITY_VALUE:
                undestroyableDir += 1
                break

        # Nach oben
        for i in range(0, y):
            if len(matrix[x]) > i and matrix[x][i] == self.INFINITY_VALUE:
                undestroyableDir += 1
                break

        # Nach unten
        for i in range(y + 1, len(matrix[x])):
            if matrix[x][i] == self.INFINITY_VALUE:
                undestroyableDir += 1
                break

        return undestroyableDir

    def setCollisonForStructure(self):
        for x in range(len(self.currentStructure.Vmatrix)):
            for y in range(len(self.currentStructure.Vmatrix[x])):
                pass

    def removeCellFromStructure(self, x, y, v):
        self.currentStructure.Vmatrix[x][y] = self.currentStructure.EMPTY_VALUE

        self.rewardForCell(v)

        if self.structureIsDestroyed(self.currentStructure.Vmatrix):
            self.generateNewRound()
        else:
            self.setCollisonForStructure()
            self.mainRend.drawStructure(self.currentStructure.Vmatrix)

    def structureIsDestroyed(self, Vmatrix):

        notDestroyed = 0
        for x in range(len(Vmatrix)):
            for y in range(len(Vmatrix[x])):
                if Vmatrix[x][y] != self.currentStructure.EMPTY_VALUE and Vmatrix[x][y] != self.INFINITY_VALUE:
                    notDestroyed += 1

        if notDestroyed == 0:
            return True
        else:
            return False

    def rewardForCell(self, v):
        self.score += len(v)
        self.mainRend.updateDisplay("Score", self.score)

    # Rotiert die aktuelle Struktur
    def rotateCurrentStructure(self, dir):

        if self.currentStructure is not None:
            self.currentStructure.Vmatrix = self.rotateMatrix(self.currentStructure.Vmatrix, dir)

            self.mainRend.drawStructure(self.currentStructure.Vmatrix)

    # Rotiert eine Matrix um 90grad
    def rotateMatrix(self, matrix, dir):
        if not matrix or not matrix[0]:
            return matrix

        rows = len(matrix)
        cols = len(matrix[0])

        # 90degree im Uhrzeigersinn
        if dir == self.ROTATE_CLOCKWISE:

            # Transponieren und dann Zeilen umkehren (bzw. jede Spalte von unten lesen)
            rotated = [[matrix[j][cols - 1 - i] for j in range(rows)] for i in range(cols)]
            return rotated

        # 90degree gegen Uhrzeigersinn
        else:
            # Transponieren und dann jede Zeile umkehren
            rotated = [[matrix[rows - 1 - j][i] for j in range(rows)] for i in range(cols)]
            return rotated

    # REFERENZ:https://claude.ai/share/b617163e-972b-4837-a947-eb01a8483f16

    def gameOver(self):
        self.isPlaying = False

        #Timer-Thread stoppen
        if self.Timer is not None:
            self.Timer.stop()

        time.sleep(0.15)

        #Eingaben blockieren
        self.mainIH.shooting = True

        #Input-Buffer komplett leeren
        while msvcrt.kbhit():
            msvcrt.getch()

        if self.currentStructure is not None:
            self.currentStructure.Vmatrix = []


        self.mainMN.changeState(3)


        time.sleep(0.25)

        self.mainIH.shooting = False

    # Wenn der Spieler das Spiel durch EXIT verlässt
    def stopGame(self):
        self.isPlaying = False

        # Timer-Thread stoppen
        if self.Timer is not None:
            self.Timer.stop()

        time.sleep(0.15)  # Kurze Pause wie bei gameOver

        # Eingaben blockieren
        self.mainIH.shooting = True

        # Input-Buffer komplett leeren
        while msvcrt.kbhit():
            msvcrt.getch()

        if self.currentStructure is not None:
            self.currentStructure.Vmatrix = []

        self.mainMN.changeState(0)  # Direkt zum Hauptmenü

        time.sleep(0.25)  # Pause wie bei gameOver

        self.mainIH.shooting = False

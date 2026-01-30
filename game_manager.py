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

    START_TIME = 15

    # NEW_ROUND_TIME_BONUS = 15 wird in config geladen


    SCORE_ROUND_BONUS = 10

    INFINITY_VALUE = "∞"
    EMPTY_VALUE = -1

    ALPHABET = ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u",
                "v", "w", "x", "y", "z"]

    round = 0
    score = 0

    currentRotation = 0
    #Zum speichern der RotationBlocks
    RotationBlocks=[]

    COMBO_TIMEOUT = 2.0  # Zeitfenster in Sekunden
    MAX_COMBO = 5  # Maximaler Multiplikator
    last_hit_time = 0  # Zeitstempel des letzten Treffers
    combo_multiplier = 1  # Aktueller Multiplikator

    Timer = None

    mainRend = None
    mainIH = None
    mainMN = None
    mainCH = None
    mainHM = None
    mainCFG = None

    currentStructure = None

    isPlaying = False

    # Zum Speichern verketteter Blöcke
    chainedBlocks = []

    def init(self):
        pass

    def setDependencies(self, mainRend, mainIH, mainMN, mainCH, mainHM,mainCFG):
        self.mainRend = mainRend
        self.mainIH = mainIH
        self.mainMN = mainMN
        self.mainCH = mainCH
        self.mainHM = mainHM
        self.mainCFG = mainCFG

    def playGame(self):
        self.isPlaying = True
        self.round = 0
        self.score = 0
        self.round = (self.mainCFG.start_round - 1) if self.mainCFG else 0

        self.Timer = timer.Timer(self.START_TIME, self.mainRend, self)
        self.Timer.startTimer()

        self.generateNewRound()

    def generateNewRound(self):
        self.round += 1

        self.currentRotation = 0

        # Kombo zurücksetzen
        self.combo_multiplier = 1
        self.last_hit_time = 0

        # Bonus Punkte ab Runde 2
        if self.round > 1:
            time_bonus = self.mainCFG.round_time_bonus if self.mainCFG else 15
            self.Timer.addTimer(time_bonus)
            self.score += self.SCORE_ROUND_BONUS
            self.mainRend.updateDisplay("Score", self.score)


        # ChainedBlocks resetten bei neuer Runde
        self.chainedBlocks = []

        self.RotationBlocks = []

        self.currentStructure = structure.Structure(self.MAX_STRUCTURE_SIZE_X, self.MAX_STRUCTURE_SIZE_Y)

        self.currentStructure.Vmatrix = self.generateNewStructure(self.getComplexityForRound(self.round))

        self.mainRend.drawStructure(self.currentStructure.Vmatrix)

    #Generiert das Level basierend auf Komplexitätsstufen
    def generateNewStructure(self, complexity=0):


        # Größe bestimmen
        if complexity <= 2:
            size = 3
        else:
            size = 4

        # Matrix initialisieren
        generated_matrix = []
        for x in range(size):
            generated_matrix.append([None] * size)

        # STUFE 0: 3x3 nur Zahlen
        if complexity == 0:
            for x in range(size):
                for y in range(size):
                    self.setCellInMatrix(x, y, generated_matrix, 0)  # Nur Zahlen

        # STUFE 1: 3x3 Zahlen + Buchstaben
        elif complexity == 1:
            for x in range(size):
                for y in range(size):
                    r = random.randint(1, 2)
                    if r == 1:
                        self.setCellInMatrix(x, y, generated_matrix, 0)  # Zahl
                    else:
                        self.setCellInMatrix(x, y, generated_matrix, 1)  # Buchstabe

        # STUFE 2: 3x3 Zahlen + Buchstaben + Infinity
        elif complexity == 2:
            for x in range(size):
                for y in range(size):
                    r = random.randint(1, 10)
                    if r <= 4:
                        self.setCellInMatrix(x, y, generated_matrix, 0)  # Zahl
                    elif r <= 8:
                        self.setCellInMatrix(x, y, generated_matrix, 1)  # Buchstabe
                    else:
                        # Infinity nur wenn lösbar
                        if self.checkCellsForSolvability(x, y, generated_matrix):
                            self.setCellInMatrix(x, y, generated_matrix, 2)
                        else:
                            self.setCellInMatrix(x, y, generated_matrix, 1)

        # STUFE 3: 4x4 Zahlen + Buchstaben
        elif complexity == 3:
            for x in range(size):
                for y in range(size):
                    r = random.randint(1, 2)
                    if r == 1:
                        self.setCellInMatrix(x, y, generated_matrix, 0)
                    else:
                        self.setCellInMatrix(x, y, generated_matrix, 1)

        # STUFE 4: 4x4 Zahlen + Buchstaben + Infinity
        elif complexity == 4:
            for x in range(size):
                for y in range(size):
                    r = random.randint(1, 10)
                    if r <= 4:
                        self.setCellInMatrix(x, y, generated_matrix, 0)
                    elif r <= 7:
                        self.setCellInMatrix(x, y, generated_matrix, 1)
                    else:
                        if self.checkCellsForSolvability(x, y, generated_matrix):
                            self.setCellInMatrix(x, y, generated_matrix, 2)
                        else:
                            self.setCellInMatrix(x, y, generated_matrix, 1)

        # STUFE 5: 4x4 + Chained Blocks
        elif complexity == 5:
            for x in range(size):
                for y in range(size):
                    r = random.randint(1, 10)
                    if r <= 4:
                        self.setCellInMatrix(x, y, generated_matrix, 0)
                    elif r <= 7:
                        self.setCellInMatrix(x, y, generated_matrix, 1)
                    else:
                        if self.checkCellsForSolvability(x, y, generated_matrix):
                            self.setCellInMatrix(x, y, generated_matrix, 2)
                        else:
                            self.setCellInMatrix(x, y, generated_matrix, 1)

            # Chained Blocks hinzufügen
            result = self.chooseChainedCells(generated_matrix)
            if result is not None:
                generated_matrix = result

        # STUFE 6: 4x4 + Chained + 1 Rotation Block
        elif complexity == 6:
            for x in range(size):
                for y in range(size):
                    r = random.randint(1, 10)
                    if r <= 4:
                        self.setCellInMatrix(x, y, generated_matrix, 0)
                    elif r <= 7:
                        self.setCellInMatrix(x, y, generated_matrix, 1)
                    else:
                        if self.checkCellsForSolvability(x, y, generated_matrix):
                            self.setCellInMatrix(x, y, generated_matrix, 2)
                        else:
                            self.setCellInMatrix(x, y, generated_matrix, 1)

            result = self.chooseChainedCells(generated_matrix)
            if result is not None:
                generated_matrix = result

            result = self.chooseRotationCells(generated_matrix, 1)  # 1 Rotation Block
            if result is not None:
                generated_matrix = result

        # STUFE 7: 4x4 + Chained + 2 Rotation Blocks
        elif complexity == 7:
            for x in range(size):
                for y in range(size):
                    r = random.randint(1, 10)
                    if r <= 4:
                        self.setCellInMatrix(x, y, generated_matrix, 0)
                    elif r <= 7:
                        self.setCellInMatrix(x, y, generated_matrix, 1)
                    else:
                        if self.checkCellsForSolvability(x, y, generated_matrix):
                            self.setCellInMatrix(x, y, generated_matrix, 2)
                        else:
                            self.setCellInMatrix(x, y, generated_matrix, 1)

            result = self.chooseChainedCells(generated_matrix)
            if result is not None:
                generated_matrix = result

            result = self.chooseRotationCells(generated_matrix, 2)  # 2 Rotation Blocks
            if result is not None:
                generated_matrix = result

        return generated_matrix

    def getComplexityForRound(self, round):

        if round == 1:
            return 0  # Zahlen
        elif round <= 3:
            return 1  # Zahlen + Buchstaben
        elif round <= 4:
            return 2 # Zahlen + Buchstaben + Infinity
        elif round <= 6:
            return 3  # 4x4
        elif round <= 7:
            return 4  #  4x4 Mit Infinity
        elif round <= 10:
            return 5  # + Chained
        elif round <= 12:
            return 6  # + 1 Rotation
        elif round <= 14:
            return 7  # + 2 Rotations
        else:
            return 7  # Maximum bleibt bei 7

    def setCellInMatrix(self, x, y, matrix, type):

        if x >= len(matrix) or y >= len(matrix[x]):
            return matrix

        # Zahl (einzeln)
        if type == 0:
            matrix[x][y] = (random.randint(1, 9), type)
        # Alphabet (einzeln)
        elif type == 1:
            matrix[x][y] = (self.ALPHABET[random.randint(0, 25)], type)
        # Infinity-Block
        elif type == 2:
            matrix[x][y] = (self.INFINITY_VALUE, type)
        # Verkettet Blöcke
        elif type == 3:
            r = random.randint(1, 36)
            if r <= 9:
                matrix[x][y] = (random.randint(1, 9), type)
            else:
                matrix[x][y] = (self.ALPHABET[random.randint(0, 25)], type)
        # Rotation Blöcke
        elif type == 4:
            r = random.randint(1, 36)
            if r <= 9:
                matrix[x][y] = (random.randint(1, 9), type)
            else:
                matrix[x][y] = (self.ALPHABET[random.randint(0, 25)], type)

        # Fehler Fall
        else:
            matrix[x][y] = (random.randint(1, 9), type)

        return matrix

    def checkCellsForSolvability(self, x, y, matrix):

        # Sammle alle betroffenen Zellen in jede Richtung
        affected_cells = []

        # Helper: Prüfe ob Zelle leer oder Infinity ist
        def is_empty_or_infinity(cell):
            if cell is None:
                return True
            if isinstance(cell, tuple):
                return cell[0] == self.EMPTY_VALUE or cell[0] == self.INFINITY_VALUE
            return cell == self.EMPTY_VALUE or cell == self.INFINITY_VALUE

        # Nach links
        for i in range(x - 1, -1, -1):
            if i < len(matrix) and y < len(matrix[i]):
                if is_empty_or_infinity(matrix[i][y]):
                    break
                affected_cells.append((i, y))
            else:
                break

        # Nach rechts
        for i in range(x + 1, len(matrix)):
            if y < len(matrix[i]):
                if is_empty_or_infinity(matrix[i][y]):
                    break
                affected_cells.append((i, y))
            else:
                break

        # Nach oben
        if x < len(matrix):
            for i in range(y - 1, -1, -1):
                if i < len(matrix[x]):
                    if is_empty_or_infinity(matrix[x][i]):
                        break
                    affected_cells.append((x, i))
                else:
                    break

        # Nach unten
        if x < len(matrix):
            for i in range(y + 1, len(matrix[x])):
                if is_empty_or_infinity(matrix[x][i]):
                    break
                affected_cells.append((x, i))

        # Prüfe jede betroffene Zelle: Hätte sie mehr als 2 Infinity-Nachbarn?
        for nx, ny in affected_cells:
            # Zähle bereits vorhandene Infinity-Nachbarn
            existing_infinity = self.countUndestroyableNeighborCells(nx, ny, matrix)
            # +1 weil wir gerade einen neuen Infinity an (x,y) setzen wollen
            if existing_infinity + 1 > 2:
                return False

        return True

    def countUndestroyableNeighborCells(self, x, y, matrix):
        undestroyableDir = 0

        # Nach links
        for i in range(x - 1, -1, -1):
            if i < len(matrix) and y < len(matrix[i]):
                if matrix[i][y] is not None and matrix[i][y][0]==self.INFINITY_VALUE:
                    undestroyableDir += 1
                    break


        # Nach rechts
        for i in range(x + 1, len(matrix)):
            if y < len(matrix[i]):
                if matrix[i][y] is not None and matrix[i][y][0]==self.INFINITY_VALUE:
                    undestroyableDir += 1
                    break


        # Nach oben
        if x < len(matrix):
            for i in range(y - 1, -1, -1):
                if i < len(matrix[x]):
                    if matrix[i][y] is not None and matrix[i][y][0]==self.INFINITY_VALUE:
                        undestroyableDir += 1
                        break


        # Nach unten
        if x < len(matrix):
            for i in range(y + 1, len(matrix[x])):
                if matrix[i][y] is not None and matrix[i][y][0]==self.INFINITY_VALUE:
                    undestroyableDir += 1
                    break


        return undestroyableDir

    def rewardForCell(self):
        current_time = time.time()

        # Prüfen ob Treffer innerhalb der Frist passiert
        if current_time - self.last_hit_time <= self.COMBO_TIMEOUT:
            if self.combo_multiplier < self.MAX_COMBO:
                self.combo_multiplier += 1
        else:
            # Combo unterbrochen: Reset auf 1
            self.combo_multiplier = 1

        # Zeitstempel für den nächsten Vergleich speichern
        self.last_hit_time = current_time

        # Punkte basierend auf Combo vergeben
        self.score += (1 * self.combo_multiplier)

        # Anzeigen aktualisieren
        self.mainRend.updateDisplay("Score", self.score)
        self.mainRend.updateDisplay("Combo", self.combo_multiplier)

    def removeCellFromStructure(self, x, y):
        # EMPTY_VALUE als Tuple setzen
        self.currentStructure.Vmatrix[x][y] = (self.EMPTY_VALUE, 0)

        self.rewardForCell()

        if self.structureIsDestroyed(self.currentStructure.Vmatrix):
            self.generateNewRound()
        else:
            self.mainRend.drawStructure(self.currentStructure.Vmatrix)

    def structureIsDestroyed(self, Vmatrix):
        notDestroyed = 0

        for x in range(len(Vmatrix)):
            for y in range(len(Vmatrix[x])):
                cell = Vmatrix[x][y]

                # Tuple extrahieren
                if isinstance(cell, tuple):
                    cell_value = cell[0]
                    cell_type = cell[1]
                else:
                    continue  # Überspringe falls kein Tuple

                # Überspringe EMPTY, INFINITY und VERKETTETE Blöcke
                if cell_value == self.EMPTY_VALUE:
                    continue
                elif cell_value == self.INFINITY_VALUE:
                    continue
                elif cell_type == 3:
                    notDestroyed += 1
                    continue
                elif cell_type==4:
                    notDestroyed+=1
                    continue

                # Normale Blöcke zählen
                notDestroyed += 1

        return notDestroyed == 0

    def rotateCurrentStructure(self, dir):
        if self.currentStructure is None:
            return

        #Current Rotation updaten
        if dir == self.ROTATE_CLOCKWISE:
            self.currentRotation= (self.currentRotation+1)%4
        else:
            self.currentRotation= (self.currentRotation-1)%4

        # Alte Dimensionen speichern
        old_rows = len(self.currentStructure.Vmatrix)
        old_cols = len(self.currentStructure.Vmatrix[0]) if old_rows > 0 else 0

        # Matrix rotieren (nur im Speicher)
        self.currentStructure.Vmatrix = self.rotateMatrix(self.currentStructure.Vmatrix, dir)

        # Koordinaten der verketteten Blöcke aktualisieren
        if self.chainedBlocks:
            new_chained = []
            if dir == self.ROTATE_CLOCKWISE:
                # (r, c) -> (cols - 1 - c, r)
                for pos, activated in self.chainedBlocks:
                    r, c = pos
                    new_r = (old_cols - 1 - c)
                    new_c = r
                    new_chained.append(((new_r, new_c), activated))
            else:
                # Counter-clockwise: (r, c) -> (c, rows - 1 - r)
                for pos, activated in self.chainedBlocks:
                    r, c = pos
                    new_r = c
                    new_c = (old_rows - 1 - r)
                    new_chained.append(((new_r, new_c), activated))

            self.chainedBlocks = new_chained

        #RotationBlocks Positoin updaten
        if self.RotationBlocks:
            new_rotation_blocks = []
            if dir == self.ROTATE_CLOCKWISE:
                for pos, needed_rotation in self.RotationBlocks:
                    r, c = pos
                    new_r = (old_cols - 1 - c)
                    new_c = r
                    new_rotation_blocks.append(((new_r, new_c), needed_rotation))
            else:
                for pos, needed_rotation in self.RotationBlocks:
                    r, c = pos
                    new_r = c
                    new_c = (old_rows - 1 - r)
                    new_rotation_blocks.append(((new_r, new_c), needed_rotation))
            self.RotationBlocks = new_rotation_blocks

        # Neue Matrix zeichnen
        self.mainRend.drawStructure(self.currentStructure.Vmatrix)

    # Rotiert eine Matrix um 90grad
    def rotateMatrix(self, matrix, dir):
        if not matrix or not matrix[0]:
            return matrix

        rows = len(matrix)
        cols = len(matrix[0])

        # 90degree im Uhrzeigersinn
        if dir == self.ROTATE_CLOCKWISE:
            # Transponieren und dann Zeilen umkehren
            rotated = [[matrix[j][cols - 1 - i] for j in range(rows)] for i in range(cols)]
            return rotated
        # 90degree gegen Uhrzeigersinn
        else:
            # Transponieren und dann jede Zeile umkehren
            rotated = [[matrix[rows - 1 - j][i] for j in range(rows)] for i in range(cols)]
            return rotated

    "REFERENZ:https://chatgpt.com/s/t_6962b94deeb08191a4114eb09551a3c0"
    "Matrix-Rotieren Logik KI generiert"

    def gameOver(self):
        self.isPlaying = False

        # Timer-Thread stoppen
        if self.Timer is not None:
            self.Timer.stop()

        time.sleep(0.15)

        # Eingaben blockieren
        self.mainIH.shooting = True

        # Input-Buffer komplett leeren
        while msvcrt.kbhit():
            msvcrt.getch()

        if self.currentStructure is not None:
            self.currentStructure.Vmatrix = []

        self.mainMN.changeState(3)

        time.sleep(0.25)

        # Prüfe ob es ein Highscore ist
        if self.mainHM and self.mainHM.is_highscore(self.score):
            # Warte auf ENTER oder ESC
            while True:
                if msvcrt.kbhit():
                    key = msvcrt.getch()

                    # ENTER: Name eingeben
                    if key == b'\r':
                        self.mainMN.changeState(5)  # Name Eingabe Screen
                        name = self.mainRend.get_name_input()

                        if name:
                            # Highscore speichern
                            was_added, rank = self.mainHM.add_or_update_highscore(
                                name, self.score, self.round
                            )

                            # Bestätigung anzeigen
                            if rank:
                                self.mainRend.draw_at(40, 20,
                                                      f"Highscore gespeichert! Platz #{rank}")
                                time.sleep(2)

                        # Zurück zum Hauptmenü
                        self.mainMN.changeState(0)
                        break

                    # ESC - Überspringen
                    elif key == b'\x1b':
                        self.mainMN.changeState(0)
                        break

                time.sleep(0.05)
        else:
            # Kein Highscore -> nach kurzer Pause zurück zum Menü
            time.sleep(2)
            self.mainMN.changeState(0)

        self.mainIH.shooting = False

    # Wenn der Spieler das Spiel durch EXIT verlässt
    def stopGame(self):
        self.isPlaying = False

        # Timer-Thread stoppen
        if self.Timer is not None:
            self.Timer.stop()

        time.sleep(0.15)

        # Eingaben blockieren
        self.mainIH.shooting = True

        # Input-Buffer komplett leeren
        while msvcrt.kbhit():
            msvcrt.getch()

        if self.currentStructure is not None:
            self.currentStructure.Vmatrix = []

        self.mainMN.changeState(0)  # Direkt zum Hauptmenü

        time.sleep(0.25)

        self.mainIH.shooting = False

    # Aktiviert eine chained Cell
    def activateChainedCell(self, x, y):
        if len(self.chainedBlocks) == 0:
            return

        for i in range(len(self.chainedBlocks)):
            pos, activated = self.chainedBlocks[i]
            if pos == (x, y):
                # Setze diese Zelle auf aktiviert
                self.chainedBlocks[i] = (pos, True)

                # Zeichnen für Farbfeedback
                self.mainRend.drawStructure(self.currentStructure.Vmatrix)

                # Prüfe ob beide Zellen aktiviert sind
                if self.areBothChainedCellsActivated():
                    # Entferne beide Zellen
                    pos1 = self.chainedBlocks[0][0]
                    pos2 = self.chainedBlocks[1][0]

                    self.chainedBlocks = []

                    # Entfernen der Zellen
                    self.removeCellFromStructure(pos1[0], pos1[1])
                    self.removeCellFromStructure(pos2[0], pos2[1])

                break

    # Überprüfe ob beide Zellen aktiviert sind
    def areBothChainedCellsActivated(self):
        if len(self.chainedBlocks) != 2:
            return False
        return self.chainedBlocks[0][1] and self.chainedBlocks[1][1]

    # Setzt die Aktivierungsflags der Zellen zurück
    def resetChainedCells(self):
        if len(self.chainedBlocks) == 0:
            return

        anyActivated = False
        for i in range(len(self.chainedBlocks)):
            if self.chainedBlocks[i][1]:
                anyActivated = True

        if anyActivated:
            for i in range(len(self.chainedBlocks)):
                pos, _ = self.chainedBlocks[i]
                self.chainedBlocks[i] = (pos, False)

                # Neuzeichnen damit Farbe zurückgesetzt wird
            if self.currentStructure and self.mainRend:
                self.mainRend.drawStructure(self.currentStructure.Vmatrix)

    def chooseChainedCells(self, matrix):

        candidates = []

        # Sammle gültige Kandidaten
        for x in range(len(matrix)):
            for y in range(len(matrix[x])):
                cell = matrix[x][y]

                value, typ = cell[0], cell[1]

                # Überspringe Infinity
                if typ == 2:
                    continue

                candidates.append((x, y))

        # Wenn nicht genug Kandidaten, gib Matrix unverändert zurück
        if len(candidates) < 2:
            return matrix

        # Wähle zwei verschiedene Kandidaten
        random.shuffle(candidates)
        c1 = candidates[0]
        candidates.remove(c1)

        # Suche einen gültigen zweiten Partner
        c2 = None
        for candidate in candidates:
            # Prüfe ob Kandidat maximal 2 Infinity-Nachbarn hat
            # (da c1 als verketteter Block die 3. Richtung blockieren könnte)
            if self.countUndestroyableNeighborCells(candidate[0], candidate[1], matrix) <= 2:
                c2 = candidate
                break

        # Falls kein legitimer zweiter Partner gefunden wurde, gib Matrix zurück unverändert
        if c2 is None:
            return matrix

        # Setze den Zelltyp auf 3
        v1 = matrix[c1[0]][c1[1]][0]
        v2 = matrix[c2[0]][c2[1]][0]
        matrix[c1[0]][c1[1]] = (v1, 3)
        matrix[c2[0]][c2[1]] = (v2, 3)

        # chainedBlocks speichern
        self.chainedBlocks = [(c1, False),(c2, False)]

        return matrix

    #Wählt einen Block aus der Rotationsblock sein kann und setzt seine zerstörbare Rotation
    def chooseRotationCells(self, matrix, count=1):


        for _ in range(count):
            candidates = []
            for x in range(len(matrix)):
                for y in range(len(matrix[x])):
                    cell_type = (matrix[x][y])[1]
                    # Nur Zellen die noch nicht Infinity, Chained oder Rotation sind
                    if cell_type != 2 and cell_type != 3 and cell_type != 4:
                        candidates.append((x, y))

            if len(candidates) == 0:
                break  # Keine weiteren Kandidaten verfügbar

            random.shuffle(candidates)
            c1 = candidates[0]

            # Finde mögliche Rotation
            possible_rotation = self.FindPossibleRotation(c1[0], c1[1], matrix)

            # Ändere nur Typ
            original_value = matrix[c1[0]][c1[1]][0]
            matrix[c1[0]][c1[1]] = (original_value, 4)

            self.RotationBlocks.append(((c1[0], c1[1]), possible_rotation))

        return matrix

    #Finde für einen Block alle möglichen Rotationen, die für RotationBlock geeignet sind
    def FindPossibleRotation(self, x, y, matrix):

        undestroyable = self.FindUndestroyableDir(x, y, matrix)
        # Links=0, Oben=1, Rechts=2, Unten=3

        possible_rotations = []

        # Rotation 0 möglich wenn Links nicht blockiert
        if undestroyable[0] == 0:
            possible_rotations.append(0)

        # Rotation 1 möglich wenn Unten nicht blockiert
        if undestroyable[1] == 0:
            possible_rotations.append(3)

        # Rotation 2 möglich wenn Rechts nicht blockiert
        if undestroyable[2] == 0:
            possible_rotations.append(2)

        # Rotation 3 möglich wenn Oben nicht blockiert
        if undestroyable[3] == 0:
            possible_rotations.append(1)


        if len(possible_rotations) == 0:
            return 0

        return random.choice(possible_rotations)

    #Zählt in jede richtung von x,y Infinity Blöcke und markiert einen flag im Richtungsarray
    def FindUndestroyableDir(self, x, y, matrix):
        #0:Links 1:Oben 2:Rechts 3:Unten
        undestroyableDir = [0,0,0,0]

        # Nach links
        for i in range(x - 1, -1, -1):
            if i < len(matrix) and y < len(matrix[i]):
                if matrix[i][y] is not None and matrix[i][y][0] == self.INFINITY_VALUE:
                    undestroyableDir[0]=1
                    break


        # Nach oben
        if x < len(matrix):
            for i in range(y - 1, -1, -1):
                if i < len(matrix[x]):
                    if matrix[x][i] is not None and matrix[x][i][0] == self.INFINITY_VALUE:
                        undestroyableDir[1] = 1
                        break


        # Nach rechts
        for i in range(x + 1, len(matrix)):
            if y < len(matrix[i]):
                if matrix[i][y] is not None and matrix[i][y][0] == self.INFINITY_VALUE:
                    undestroyableDir[2] = 1
                    break



        # Nach unten
        if x < len(matrix):
            for i in range(y + 1, len(matrix[x])):
                if matrix[x][i] is not None and matrix[x][i][0] == self.INFINITY_VALUE:
                    undestroyableDir[3] = 1
                    break


        return undestroyableDir


    def resetRotationBlocks(self, x, y, dir):
        for i in range(len(self.RotationBlocks)):
            if self.RotationBlocks[i][0] == (x, y):
                self.RotationBlocks.remove(((x, y), dir))
                break
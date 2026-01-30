# Verwaltet alle Kollisonen
import re

class CollisionHandler:
    # Negative Werte entsprechen Btn Werte
    START_VALUE = -1
    QUIT_VALUE = -2
    BACK_TO_MAIN_MENU_VALUE = -3
    HIGHSCORE_VALUE = -4

    mainMN = None
    mainGM = None

    collision_grid = []

    def __init__(self, gameWidth, gameHeight):
        for x in range(gameWidth):
            self.collision_grid.append([])
            for y in range(gameHeight):
                self.collision_grid[x].append(0)

    def setDependencies(self, mainMN, mainGM):
        self.mainMN = mainMN
        self.mainGM = mainGM

    def setCollisionDetection(self, x, y, value):
        self.collision_grid[x][y] = value

    def removeCollisionDetection(self, x, y):
        self.collision_grid[x][y] = 0

    def removeAllCollisionDetection(self):
        for x in range(len(self.collision_grid)):
            for y in range(len(self.collision_grid[x])):
                self.removeCollisionDetection(x, y)

    # Reagiert bei Kollision
    def executeCollision(self, x, y, forChar=" "):

        if x < 0 or y < 0:
            return
        if x >= len(self.collision_grid) or y >= len(self.collision_grid[x]):
            return

        v = self.collision_grid[x][y]

        if v == self.START_VALUE:
            self.mainMN.changeState(2)
        elif v == self.QUIT_VALUE:
            self.mainMN.changeState(1)
        elif v == self.BACK_TO_MAIN_MENU_VALUE:
            if self.mainGM.isPlaying:
                self.mainGM.stopGame()
            else:
                self.mainMN.changeState(0)
        elif v == self.HIGHSCORE_VALUE:
            self.mainMN.changeState(4)
        else:
            # v ist hier ein Tupel mit [(Position x, Position y), Wert]
            cell_value = str(v[1])

            # Entferne ANSI-Codes für Vergleich um an den Wert zu kommen
            if "\033[" in cell_value:
                cell_value = re.sub(r'\033\[[0-9;]+m', '', cell_value)

            # Vergleiche nur erstes Zeichen
            if len(cell_value) > 0 and str(forChar) == cell_value[0]:
                index_x = v[0][0]
                index_y = v[0][1]

                # Überprüfe ob die Zelle verkettet ist
                isChained = False
                for i in range(len(self.mainGM.chainedBlocks)):
                    if self.mainGM.chainedBlocks[i][0] == (index_x, index_y):
                        isChained = True
                        # Verkettete Zelle aktivieren
                        self.mainGM.activateChainedCell(index_x, index_y)
                        break

                #Überprüfe ob die Zelle Rotation Block ist
                isRotation = False
                for i in range(len(self.mainGM.RotationBlocks)):
                    if self.mainGM.RotationBlocks[i][0] == (index_x, index_y):
                        isRotation = True

                        if self.mainGM.RotationBlocks[i][1] == self.mainGM.currentRotation:
                            self.mainGM.removeCellFromStructure(index_x, index_y)
                            self.mainGM.resetRotationBlocks(index_x, index_y, self.mainGM.currentRotation)
                            break

                # Normale Zelle einfach entfernen und verkettete Blöcke resetten
                if not isChained and not isRotation:
                    self.mainGM.removeCellFromStructure(index_x, index_y)
                    self.mainGM.resetChainedCells()

            # Falsches Zeichen verkette Blöcke resetten
            else:
                self.mainGM.resetChainedCells()
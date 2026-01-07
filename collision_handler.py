import sys

#Verwaltet alle Kollisonen
class CollisionHandler:

    #Wichtige Collision Detection Werte
    #Negative Werte entsprechen Btn Werte
    START_VALUE = -1
    QUIT_VALUE = -2
    BACK_TO_MAIN_MENU_VALUE = -3


    mainMN=None
    mainGM=None

    collision_grid = []

    def __init__(self,gameWidth,gameHeight):



        for x in range(gameWidth):
            self.collision_grid.append([])
            for y in range(gameHeight):
                self.collision_grid[x].append(0)

    def setDependencies(self,mainMN,mainGM):
        self.mainMN = mainMN
        self.mainGM = mainGM

    def setCollisionDetection(self,x,y,value):
        self.collision_grid[x][y] = value

    def removeCollisionDetection(self,x,y):
        self.collision_grid[x][y] = 0

    def removeAllCollisionDetection(self):
        for x in range(len(self.collision_grid)):
            for y in range(len(self.collision_grid[x])):
                self.removeCollisionDetection(x,y)

    def executeCollision(self,x,y,forChar=" "):
        v = self.collision_grid[x][y]

        if v == self.START_VALUE:
            self.mainMN.changeState(2)
        elif v== self.QUIT_VALUE:
            self.mainMN.changeState(1)

        elif v==self.BACK_TO_MAIN_MENU_VALUE:
            self.mainGM.stopGame()

        else:
            #v ist hier ein Tupel
            #Wenn das geschossen Zeichen mit dem Zellenwert übereinstimmt
            if str(forChar) == str(v[1]):
                index_x = v[0][0]
                index_y = v[0][1]

                # Entfernen der Zelle
                self.mainGM.removeCellFromStructure(index_x,index_y,v[1])



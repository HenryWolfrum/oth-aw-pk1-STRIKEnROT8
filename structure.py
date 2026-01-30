#Verwaltet den Aufbau von Strukturen im Spiel
class Structure:


    Vmatrix =[]


    def __init__(self,maxSizeX,maxSizeY):

        self.Vmatrix =[]

        for x in range (maxSizeX):
            self.Vmatrix.append([])
            for y in range (maxSizeY):
                self.Vmatrix[x].append(y)


    def changeValue(self,x,y,nValue):
        self.Vmatrix[x][y] = nValue
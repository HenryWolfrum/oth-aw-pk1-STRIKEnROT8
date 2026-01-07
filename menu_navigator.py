#Verwaltet die Navigation durch das Menu
import os
import sys

class MenuNavigator:

    #0:StartMenü 1:SpielBeenden 2:StarteSpiel
    state = 0

    mainRend=None
    mainGM=None

    def __init__(self):
        pass

    def setDependencies(self,mainRend,mainGM):
        self.mainRend = mainRend
        self.mainGM = mainGM

    def changeState(self,Nstate=0):
        self.state = Nstate

        if Nstate == 0:
            #Setzt automatisch Screen
            self.mainRend.setScreen(self.state)
        elif Nstate == 1:
            os.system('cls')
            sys.exit()
        elif Nstate == 2:
            self.mainRend.setScreen(self.state)
            self.mainGM.playGame()
        elif Nstate == 3:
            self.mainRend.setScreen(self.state)

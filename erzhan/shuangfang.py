import pygame
from random import choice
from shoudu import ShouDu
# from bingli import ShiBing,Tank,Plane

class Shuangfang:
    def __init__(self, zhenying, game):
        self.zhenying = zhenying
        
        self.rect = []
        self.rect[0] = self.game.CELLSIZE * 1.5
        self.rect[1] = self.game.CELLSIZE * 0.5 if self.zhenying else self.game.CELLSIZE * 2.5
        self.binglis = []
        self.shoudu = ShouDu(zhenying, self)
        self.game = game
        self.jinengs = []
        self.leftgezicount = 0
        self.rightgezicount = 0
        

    def chouka(self,kas):
        ka = choice(kas)
        ka.draw()
        kas.remove(ka)
        if ka.type == "jineng":
            self.jinengs.append(ka)
        elif ka.type == "bingli":
            self.binglis.append(ka.bingli_type(self.zhenying, (self.addandreturn(self.leftgezicount,2) if self.leftgezicount > self.rightgezicount else self.addandreturn(self.rightgezicount,0) ,self.addandreturn(self.rightgezicount,1) if self.leftgezicount > self.rightgezicount else 0,0),self.game,self.jinengs))
        elif ka.type == "gongneng":
            ka.gongneng(self.binglis,self.shoudu)

    def addandreturn(self,add,return_num):
        add += 1
        return return_num
from random import randint
import pygame
class Bingli:
    def __init__(self, name, zhenying, gezi, game, image, jinengs):
        self.name = name
        self.zhenying = zhenying
        self.gezi = gezi
        self.game = game
        self.gongji_num = randint(1, 10)
        self.fangyu_num = randint(1, 10)
        self.jinengs = jinengs
        self.shengming = 20
        self.image = image
        self.duifang = 1 if zhenying == 0 else 0
    
    def _yidong(self, fangxiang):
        if fangxiang == "y":
            if self.gezi[1] == 1:
                return False
            else:
                self.gezi[1] += 1
                return True
        else:
            if self.gezi[0] == 1:
                return False
            else:
                self.gezi[0] = 1
                return True
        
    def _gongji(self):
        if self.gezi[1] == 1:
            return self.game.pan[self.gezi[0]][self.duifang].kill(self.gongji_num)
        else:
            return False
        
    def add_jineng(self, jineng):
        self.jinengs.append(jineng)
    
    def kill(self, gongjili):
        self.shengming -= gongjili/self.fangyu_num*2
        if self.shengming <= 0:
            for jineng in self.jinengs:
                jineng.run("killed")
            self.game.binglis.remove(self)

    def draw(self):
        self.game.screen.blit(self.image, ((self.gezi[0]+0.5)*self.game.CELL_SIZE,(self.gezi[1]+0.5)*self.game.CELL_SIZE))
    
    def gongji(self):
        for jineng in self.jinengs:
            jineng.run("gongji")
        return self._gongji()
    
    def yidong(self, fangxiang):
        for jineng in self.jinengs:
            jineng.run("yidong")
        return self._yidong(fangxiang)

class ShiBing(Bingli):
    def __init__(self, zhenying, gezi, game, jinengs):
        super().__init__("ShiBing", zhenying, gezi, game, pygame.image.load("images/shibing.png"), jinengs)

class Tank(Bingli):
    def __init__(self, zhenying, gezi, game, jinengs):
        super().__init__("Tank", zhenying, gezi, game, pygame.image.load("images/tank.png"), jinengs)
    
    def _yidong(self, fangxiang):
        return False
    
    def _gongji(self):
        return self.game.pan[self.gezi[0]][self.duifang].kill(self.gongji_num)
    
class Plane(Bingli):
    def __init__(self,  zhenying, gezi, game, jinengs):
        super().__init__("Plane", zhenying, gezi, game, pygame.image.load("images/plane.png") , jinengs)
    
    def _yidong(self, fangxiang):
        return False
    
    def _gongji(self):
        return self.game.pan[1][self.duifang].kill(self.gongji_num)
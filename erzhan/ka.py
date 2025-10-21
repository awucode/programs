from random import choice
class KA:
    def __init__(self,typen,game):
        self.type = typen
        self.game = game

class Jineng_KA(KA):
    def __init__(self,game):
        super().__init__("jineng",game)
    
    def run(self,typen):
        pass

class WangYu_KA(Jineng_KA):
    def __init__(self,game):
        super().__init__(game)

    def run(self,typen,shibing):
        if typen == "killed":
            
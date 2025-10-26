import json
import pygame

class Map:
    def __init__(self,map_file_name,game):
        self.map_file_name = map_file_name
        self.map_data = []
        self.load_map()
        self.game = game
        self.originalx = 0
        self.originaly = 0

    def load_map(self):
        with open("maps\\" + self.map_file_name, 'r') as f:
            self.map_data = json.load(f)

    def draw(self):
        for row in self.map_data:
            for col in row:
                self.game.player.x

import version
import map
import player
import pygame

class SeaEscape:
    def __init__(self):
        self.version = version.VersionConfig()
        self.screen = pygame.display.set_mode((800, 600))
        self.clock = pygame.time.Clock()
        self.running = True
        self.player = player.Player(self)
        

    def run(self):
        while self.running:
            self.clock.tick(60)
            self.events()
            self.update()
            self.draw()

    def events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT: 
                self.running = False

    def update(self):
        pass

    def draw(self):
        self.screen.fill((0, 0, 0))
        pygame.display.flip()
    
if __name__ == "__main__":
    sea_escape = SeaEscape()
    sea_escape.run()
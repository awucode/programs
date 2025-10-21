import pygame

class BaseUI:
    def __init__(self):
        self.surfaces = []

    def blit(self, surface,*args):
        x_left_max = 0
        y_top_max = 0
        x_right_max = 0
        y_bottom_max = 0
        for s in self.surfaces:
            x_left_max = max(x_left_max, s.get_rect().left)
            y_top_max = max(y_top_max, s.get_rect().top)
            x_right_max = max(x_right_max, s.get_rect().right)
            y_bottom_max = max(y_bottom_max, s.get_rect().bottom)
        surface.blit(self.surfaces[0],(x_left_max,y_top_max))
        return pygame.Rect(x_left_max,y_top_max,x_right_max-x_left_max,y_bottom_max-y_top_max)
        
class Button(BaseUI):
    def __init__(self, text="OK", font=pygame.font.Font(None, 30), color=(255, 255, 255), width=100, height=50, action=None, action_args=None):
        super().__init__()
        self.text = text
        self.font = font
        self.color = color
        self.width = width
        self.height = height
        self.action = action
        self.action_args = action_args
        self.surface = pygame.Surface((width, height))
        self.surface.fill(color)
        self.rect = self.surface.get_rect()
        self.text_surface = font.render(text, True, (0, 0, 0))
        self.text_rect = self.text_surface.get_rect()
        self.text_rect.center = self.rect.center
        self.surfaces.append(self.surface)
        self.surfaces.append(self.text_surface)

    def update(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            if self.rect.collidepoint(event.pos):
                if self.action and self.action_args:
                    self.action(*self.action_args)
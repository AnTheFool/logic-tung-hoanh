import pygame
from utils.constants import *

class MovingHorizontal:
    def __init__(self, x, y, width, height, color, text = '', 
                 text_color = BLACK,
                 speed = BASE_SPEED,
                 font_path = None, 
                 font_size = DEFAULT_FONT_SIZE):
        self.x = x
        self.y = y
        self.width, self.height = width, height
        self.color = color
        self.text, self.text_color = text, text_color
        self.speed = speed
        self.font = pygame.font.Font(font_path, font_size) if font_path else pygame.font.SysFont(None, font_size)

    def update(self, screen_width):
        self.x += self.speed

        # Wrap both directions on the X-axis
        if self.speed > 0 and self.x > screen_width:
            self.x = -self.width
        elif self.speed < 0 and self.x < -self.width:
            self.x = screen_width

    def draw(self, surface):
        pygame.draw.rect(surface, self.color, (self.x, self.y, self.width, self.height))
        text_surface = self.font.render(self.text, True, self.text_color)
        text_obj = text_surface.get_rect(
            center = (self.x + self.width // 2, self.y + self.height // 2)
        )
        surface.blit(text_surface, text_obj)
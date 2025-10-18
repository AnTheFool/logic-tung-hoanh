# objects/button.py

import pygame
from utils.constants import *

class Button:
    def __init__(self, x, y, width, height, text, 
                 color=GRAY, text_color=BLACK, font_path=None, font_size=30):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.color = color
        self.text_color = text_color
        
        # Sử dụng FONT_PATH từ constants nếu không có font nào được cung cấp
        font_to_use = font_path if font_path else FONT_PATH
        self.font = pygame.font.Font(font_to_use, font_size)
        
        self.text_surface = self.font.render(text, True, self.text_color)
        self.text_rect = self.text_surface.get_rect(center=self.rect.center)
        
        self.hover_color = tuple(min(255, c + 25) for c in color)
        self.is_hovered = False
        self.disabled = False

    def handle_event(self, event):
        """Kiểm tra xem nút có được click không."""
        if self.disabled:
            return False
        
        if event.type == pygame.MOUSEMOTION:
            self.is_hovered = self.rect.collidepoint(event.pos)
        
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1 and self.is_hovered:
                return True # Báo hiệu nút đã được click
        return False

    def draw(self, screen):
        # Vẽ màu nền (thay đổi khi di chuột)
        current_color = self.hover_color if self.is_hovered else self.color
        if self.disabled:
            current_color = (180, 180, 180)
        elif self.is_hovered:
            current_color = self.hover_color

        pygame.draw.rect(screen, current_color, self.rect, border_radius=10)
        
        # Vẽ chữ
        screen.blit(self.text_surface, self.text_rect)
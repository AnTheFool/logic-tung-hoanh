# objects/input_box.py

import pygame
from utils.constants import *

class InputBox:
    def __init__(self, x, y, width, height, font_path=None, font_size=24):
        self.rect = pygame.Rect(x, y, width, height)
        self.color_inactive = GRAY
        self.color_active = BLACK
        self.color = self.color_inactive
        
        self.text = ''
        self.font_to_use = font_path if font_path else FONT_PATH
        self.font = pygame.font.Font(self.font_to_use, font_size)
        
        self.active = False
        self.cursor_visible = True
        self.cursor_timer = 0
        
        self.label_text = "" # Dùng để gán nhãn (ví dụ: "1:")

        self.disabled = False

    def set_label(self, label):
        """Đặt nhãn cho ô input (ví dụ: "Ngang 1:")"""
        self.label_text = label

    def handle_event(self, event):
        if self.disabled: 
            self.active = False # Tự động tắt active
            return
        
        if event.type == pygame.MOUSEBUTTONDOWN:
            # Kích hoạt ô nếu click vào
            if self.rect.collidepoint(event.pos):
                self.active = not self.active
            else:
                self.active = False
            # Đổi màu
            self.color = self.color_active if self.active else self.color_inactive
        
        if event.type == pygame.KEYDOWN:
            if self.active:
                if event.key == pygame.K_BACKSPACE:
                    self.text = self.text[:-1]
                elif event.key == pygame.K_RETURN or event.key == pygame.K_KP_ENTER:
                    self.active = False
                    self.color = self.color_inactive
                else:
                    # Chỉ chấp nhận số
                    if event.unicode.isdigit() or (event.unicode == '?' and '?' not in self.text):
                        self.text += event.unicode

    def update(self):
        if self.disabled: 
            self.active = False
            self.cursor_visible = False
            return
        
        # Cập nhật con trỏ nhấp nháy
        if self.active:
            self.cursor_timer += 1
            if self.cursor_timer > FPS // 2: # Nửa giây
                self.cursor_visible = not self.cursor_visible
                self.cursor_timer = 0
        else:
            self.cursor_visible = False

    def draw(self, screen):
        # Vẽ nhãn (label)
        if self.label_text:
            label_surf = self.font.render(self.label_text, True, BLACK)
            label_rect = label_surf.get_rect(midright=(self.rect.x - 10, self.rect.centery))
            screen.blit(label_surf, label_rect)

        # Vẽ ô input
        current_border_color = self.color
        current_bg_color = WHITE
        
        if self.disabled:
            current_border_color = (200, 200, 200) # Màu xám nhạt
            current_bg_color = (240, 240, 240) # Màu nền xám

        pygame.draw.rect(screen, current_bg_color, self.rect) # Nền
        pygame.draw.rect(screen, current_border_color, self.rect, 2) # Viền

        # Vẽ văn bản
        text_surface = self.font.render(self.text, True, BLACK)
        screen.blit(text_surface, (self.rect.x + 5, self.rect.y + 5))
        
        # Vẽ con trỏ
        if self.active and self.cursor_visible:
            cursor_x = self.rect.x + text_surface.get_width() + 8
            pygame.draw.line(screen, BLACK, (cursor_x, self.rect.y + 8), 
                             (cursor_x, self.rect.y + self.rect.height - 8), 2)

    def get_text(self):
        return self.text.strip() or "?" # Trả về '?' nếu rỗng
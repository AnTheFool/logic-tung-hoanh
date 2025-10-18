# scenes/briefing_scene.py
# (Phiên bản 4: Tương thích với logic "2 đáp án" từ GameManager)

import pygame
import random
from scenes.base_scene import BaseScene
from utils.constants import *

class BriefingScene(BaseScene):
    # --- THAY ĐỔI 1: Sửa hàm __init__ ---
    # Nó không nhận 'mode_data' (toàn bộ) nữa
    # mà nhận 'mode' và 2 'briefing_rules' đã được GameManager chọn
    def __init__(self, game_manager, mode, briefing_rules):
        super().__init__(game_manager)
        
        self.mode = mode
        
        # Trạng thái: 'briefing' (5s), 'countdown' (3s), 'start' (1s)
        self.state = 'briefing'
        self.start_time = pygame.time.get_ticks()
        
        # Font chữ
        self.title_font = pygame.font.Font(FONT_PATH, 40)
        self.countdown_font = pygame.font.Font(FONT_PATH, 100)
        
        self.countdown_number = 3

        # --- THAY ĐỔI 2: Không cần chọn quy luật ---
        # GameManager đã chọn và gửi 2 quy luật vào 'briefing_rules'
        self.demo_rules = briefing_rules
        # self.demo_rules là list chứa 2 dict, ví dụ:
        # [ {'type': 'horizontal', 'color': (255,0,0), 'width': 100, ...},
        #   {'type': 'vertical', 'color': (0,255,0), 'width': 50, ...} ]

    def handle_events(self, events):
        # Scene này không cần tương tác
        pass 

    def update(self):
        now = pygame.time.get_ticks()
        elapsed = now - self.start_time

        if self.state == 'briefing':
            # Hết 5s "đề bài"
            if elapsed > 5000:
                self.state = 'countdown'
                self.start_time = now # Reset timer
        
        elif self.state == 'countdown':
            # Mỗi 1s, giảm số đếm
            if elapsed > 1000:
                self.countdown_number -= 1
                self.start_time = now # Reset timer
                
                # Khi đếm về 0, chuyển sang "BẮT ĐẦU"
                if self.countdown_number == 0:
                    self.state = 'start'
        
        elif self.state == 'start':
            # Hiển thị "BẮT ĐẦU" trong 1s
            if elapsed > 1000:
                # Chính thức bắt đầu game
                self.game_manager.start_gameplay()

    def draw(self, screen):
        screen.fill(WHITE)
        
        if self.state == 'briefing':
            # --- Vẽ 5s "Đề bài" ---
            
            # Tiêu đề
            title_text = self.title_font.render(f"Chuẩn bị: Mode {self.mode}", True, BLACK)
            title_rect = title_text.get_rect(center=(SCREEN_WIDTH // 2, 80))
            screen.blit(title_text, title_rect)
            
            # Lấy 2 quy luật đã chọn
            demo1 = self.demo_rules[0]
            demo2 = self.demo_rules[1]
            
            # --- VẼ VÍ DỤ 1 (Căn giữa ở 1/3 màn hình) ---
            y_pos_1 = (SCREEN_HEIGHT // 3) + 20
            x_pos_1 = (SCREEN_WIDTH - demo1['width']) // 2
            y_pos_1 = y_pos_1 - (demo1['height'] // 2)
            rect1 = (x_pos_1, y_pos_1, demo1['width'], demo1['height'])
            pygame.draw.rect(screen, demo1['color'], rect1)

            # --- VẼ VÍ DỤ 2 (Căn giữa ở 2/3 màn hình) ---
            y_pos_2 = (SCREEN_HEIGHT * 2 // 3) + 20
            x_pos_2 = (SCREEN_WIDTH - demo2['width']) // 2
            y_pos_2 = y_pos_2 - (demo2['height'] // 2)
            rect2 = (x_pos_2, y_pos_2, demo2['width'], demo2['height'])
            pygame.draw.rect(screen, demo2['color'], rect2)

        else:
            # --- Vẽ 3s Đếm ngược ---
            text_str = ""
            if self.state == 'countdown':
                text_str = str(self.countdown_number)
            elif self.state == 'start':
                text_str = "BẮT ĐẦU!"
                
            countdown_text = self.countdown_font.render(text_str, True, RED)
            text_rect = countdown_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
            screen.blit(countdown_text, text_rect)
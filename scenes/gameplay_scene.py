# scenes/gameplay_scene.py

import pygame
import random
from scenes.base_scene import BaseScene
from utils.constants import *
from objects.horizontal_move import MovingHorizontal
from objects.vertical_move import MovingVertical

# KHÔNG CẦN IMPORT CÁC FILE LOGIC Ở ĐÂY NỮA

class GameplayScene(BaseScene):
    def __init__(self, game_manager, mode_data):
        super().__init__(game_manager)
        
        # Nhận dữ liệu đã được tạo sẵn
        self.mode_data = mode_data
        self.mode = mode_data['mode']
        self.speed = mode_data['speed']
        
        # Lấy data đã tạo
        self.vertical_rules_data = mode_data['vertical_rules_data']
        self.horizontal_rules_data = mode_data['horizontal_rules_data']
        
        self.start_time = pygame.time.get_ticks()
        
        self.horizontal_groups = []
        self.vertical_groups = []
        
        self.info_font = pygame.font.Font(FONT_PATH, 20)
        self.help_font = pygame.font.Font(FONT_PATH, 18)

        # 1. Tạo đối tượng từ data (KHÔNG CẦN TẠO DATA NỮA)
        self.create_objects()
        
        # 2. (Không cần gửi đáp án, GameManager đã có sẵn)

    # --- HÀM generate_all_rules() ĐÃ BỊ XÓA ---

    def create_objects(self):
        """Tạo các đối tượng từ data đã được tạo sẵn."""
        
        # Lấy màu từ mode_data
        h_colors = self.mode_data['h_colors']
        v_colors = self.mode_data['v_colors']

        # 1. Tạo 8 hàng (MovingHorizontal)
        for i in range(NUM_ROWS): # Hàng thứ i (0-7)
            row_objects = []
            y_pos = H_START_Y + i * H_SPACING_Y
            dir_speed = self.speed * (1 if i % 2 == 0 else -1)
            
            for j in range(NUM_H_OBJECTS): # Cột thứ j (0-5)
                # Lấy số thứ 'i' từ quy luật dọc thứ 'j'
                text = str(self.vertical_rules_data[j][i])
                color = h_colors[j]
                
                obj = MovingHorizontal(
                    x = j * H_SPACING_X, y = y_pos,
                    width = H_OBJ_WIDTH, height = H_OBJ_HEIGHT,
                    color = color, text = text,
                    speed = dir_speed, font_path = FONT_PATH,
                    font_size = DEFAULT_FONT_SIZE
                )
                row_objects.append(obj)
            self.horizontal_groups.append(row_objects)

        # 2. Tạo 5 cột (MovingVertical)
        for i in range(NUM_COLS): # Cột thứ i (0-4)
            column_objects = []
            x_pos = V_START_X + i * V_SPACING_X
            dir_speed = self.speed * (1 if i % 2 == 0 else -1)
            
            for j in range(NUM_V_OBJECTS): # Hàng thứ j (0-4)
                # Lấy số thứ 'i' từ quy luật ngang thứ 'j'
                text = str(self.horizontal_rules_data[j][i])
                color = v_colors[j]

                obj = MovingVertical(
                    x = x_pos, y = j * V_SPACING_Y,
                    width = V_OBJ_WIDTH, height = V_OBJ_HEIGHT,
                    color = color, speed = dir_speed,
                    text = text, font_path = FONT_PATH,
                    font_size = DEFAULT_FONT_SIZE
                )
                column_objects.append(obj)
            self.vertical_groups.append(column_objects)

    def handle_events(self, events):
        for event in events:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    self.game_manager.go_to_answer()

    def update(self):
        for group in self.horizontal_groups:
            for obj in group:
                obj.update(SCREEN_WIDTH)
        for group in self.vertical_groups:
            for obj in group:
                obj.update(SCREEN_HEIGHT)

    def draw(self, screen):
        screen.fill(WHITE)
        for group in self.horizontal_groups:
            for obj in group:
                obj.draw(screen)
        for group in self.vertical_groups:
            for obj in group:
                obj.draw(screen)
        
        # --- Vẽ thông tin (HUD) ---
        elapsed_ticks = pygame.time.get_ticks() - self.start_time
        elapsed_seconds = elapsed_ticks // 1000
        timer_text = self.info_font.render(f"Time: {elapsed_seconds}", True, BLACK)
        screen.blit(timer_text, (10, 5))
        
        mode_text = self.info_font.render(f"Mode: {self.mode}/5 | Speed: {self.speed}", True, BLACK)
        screen.blit(mode_text, (10, 30))
        
        help_text_str = "Press [SPACE] to Answer"
        help_text = self.help_font.render(help_text_str, True, RED)
        help_text_rect = help_text.get_rect(topright=(SCREEN_WIDTH - 10, 5))
        screen.blit(help_text, help_text_rect)
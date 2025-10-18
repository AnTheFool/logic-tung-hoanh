# scenes/result_scene.py
# (Đã cập nhật để hiển thị Điểm số và Thời gian có điều kiện)

import pygame
from scenes.base_scene import BaseScene
from utils.constants import *
from objects.button import Button

class ResultScene(BaseScene):
    # --- THAY ĐỔI 1: Cập nhật __init__ ---
    # Nhận thêm total_score và total_time
    def __init__(self, game_manager, total_score, total_time):
        super().__init__(game_manager)
        
        self.total_time = total_time
        self.total_score = total_score # <<< Lưu điểm số
        
        # Font
        self.title_font = pygame.font.Font(FONT_PATH, 60)
        self.score_font = pygame.font.Font(FONT_PATH, 40) # <<< Font mới cho điểm
        self.time_font = pygame.font.Font(FONT_PATH, 35)

        # Nút Chơi lại
        self.again_button = Button(
            x=(SCREEN_WIDTH - 200) // 2,
            # (Vị trí Y sẽ được đặt lại trong hàm draw())
            y=350, 
            width=200, height=50,
            text="CHƠI LẠI",
            color=GREEN, text_color=WHITE
        )
        
        # Nút Thoát
        self.quit_button = Button(
            x=(SCREEN_WIDTH - 200) // 2,
            # (Vị trí Y sẽ được đặt lại trong hàm draw())
            y=420, 
            width=200, height=50,
            text="THOÁT",
            color=RED, text_color=WHITE
        )

    def handle_events(self, events):
        for event in events:
            if self.again_button.handle_event(event):
                self.game_manager.start_game(restart=True) # Yêu cầu restart
            
            if self.quit_button.handle_event(event):
                self.game_manager.running = False

    def update(self):
        pass # Không có gì để cập nhật

    def draw(self, screen):
        screen.fill(WHITE)
        
        # Tiêu đề
        title_text = self.title_font.render("HOÀN THÀNH!", True, GREEN)
        # (Dịch tiêu đề lên trên)
        title_rect = title_text.get_rect(center=(SCREEN_WIDTH // 2, 100))
        screen.blit(title_text, title_rect)
        
        # --- THAY ĐỔI 2: Hiển thị Điểm số ---
        score_text_str = f"Kết quả: {self.total_score} / 5"
        score_text = self.score_font.render(score_text_str, True, BLACK)
        score_rect = score_text.get_rect(center=(SCREEN_WIDTH // 2, 200))
        screen.blit(score_text, score_rect)
        
        # --- THAY ĐỔI 3: Hiển thị Thời gian có điều kiện ---
        # (Chỉ hiển thị nếu người chơi trả lời đúng ít nhất 1 câu)
        if self.total_time > 0:
            time_text_str = f"Tổng thời gian (câu đúng): {self.total_time} giây"
            time_text = self.time_font.render(time_text_str, True, GRAY)
            time_rect = time_text.get_rect(center=(SCREEN_WIDTH // 2, 260))
            screen.blit(time_text, time_rect)
        
        # --- THAY ĐỔI 4: Căn lại vị trí nút ---
        # (Dịch các nút xuống dưới để có chỗ cho điểm số)
        self.again_button.rect.center = (SCREEN_WIDTH // 2, 350)
        self.quit_button.rect.center = (SCREEN_WIDTH // 2, 420)
        
        # (Cập nhật lại vị trí văn bản của nút sau khi di chuyển)
        self.again_button.text_rect = self.again_button.text_surface.get_rect(
            center=self.again_button.rect.center
        )
        self.quit_button.text_rect = self.quit_button.text_surface.get_rect(
            center=self.quit_button.rect.center
        )
        
        # Vẽ các nút
        self.again_button.draw(screen)
        self.quit_button.draw(screen)
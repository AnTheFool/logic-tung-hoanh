# scenes/answer_scene.py
# (Phiên bản 3: Có trạng thái Feedback 3s)

import pygame
from scenes.base_scene import BaseScene
from utils.constants import *
from objects.input_box import InputBox
from objects.button import Button

class AnswerScene(BaseScene):
    def __init__(self, game_manager, briefing_rules):
        super().__init__(game_manager)
        
        self.input_boxes = []
        
        # Font
        self.title_font = pygame.font.Font(FONT_PATH, 40)
        self.feedback_font = pygame.font.Font(FONT_PATH, 50) # Font cho "Đúng/Sai"
        self.answer_font = pygame.font.Font(FONT_PATH, 24) # Font cho đáp án
        
        # --- THÊM STATE (TRẠNG THÁI) ---
        self.state = 'entering' # 'entering' -> 'feedback'
        self.feedback_start_time = 0
        self.feedback_duration = 3000 # 3 giây
        
        # Lưu kết quả
        self.is_correct = False
        self.correct_answers_str = []
        self.rules_labels = [rule['label'] for rule in briefing_rules] # Lưu nhãn

        # --- TẠO 2 Ô INPUT ĐỘNG ---
        box_width = 150
        box_height = 40
        y_pos_1 = (SCREEN_HEIGHT // 2) - 50
        y_pos_2 = (SCREEN_HEIGHT // 2) + 20
        positions = [y_pos_1, y_pos_2]

        for i, rule in enumerate(briefing_rules):
            x = (SCREEN_WIDTH - box_width) // 2
            y = positions[i]
            box = InputBox(x, y, box_width, box_height)
            box.set_label(rule['label'] + ":") 
            self.input_boxes.append(box)
            
        # Nút nộp bài
        self.submit_button = Button(
            x=(SCREEN_WIDTH - 200) // 2,
            y=y_pos_2 + 70,
            width=200, height=50,
            text="XÁC NHẬN",
            color=GREEN, text_color=WHITE
        )
        
    def handle_events(self, events):
        # Chỉ xử lý input nếu đang ở trạng thái 'entering'
        if self.state == 'entering':
            for event in events:
                for box in self.input_boxes:
                    box.handle_event(event)
                
                if self.submit_button.handle_event(event):
                    self.submit_answers()

    def update(self):
        if self.state == 'entering':
            for box in self.input_boxes:
                box.update()
        
        elif self.state == 'feedback':
            # Nếu đang feedback, kiểm tra timer
            now = pygame.time.get_ticks()
            if now - self.feedback_start_time > self.feedback_duration:
                # Hết 3s, báo GameManager chuyển mode
                self.game_manager.proceed_to_next_mode()

    def submit_answers(self):
        # Lấy 2 câu trả lời
        user_answers = [box.get_text() for box in self.input_boxes]
        
        # Gửi cho GameManager kiểm tra
        results = self.game_manager.check_answers(user_answers)
        
        # --- CHUYỂN SANG TRẠNG THÁI FEEDBACK ---
        self.state = 'feedback'
        self.feedback_start_time = pygame.time.get_ticks()
        self.is_correct = results['correct']
        self.correct_answers_str = results['correct_answers']
        
        # Vô hiệu hóa tất cả input
        for box in self.input_boxes:
            box.disabled = True
        self.submit_button.disabled = True

    def draw(self, screen):
        # Làm mờ GameplayScene bên dưới
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((255, 255, 255, 220)) 
        screen.blit(overlay, (0, 0))
        
        # Vẽ 2 ô input (sẽ tự vẽ mờ nếu bị disabled)
        for box in self.input_boxes:
            box.draw(screen)
            
        # Vẽ nút nộp bài (sẽ tự vẽ mờ nếu bị disabled)
        self.submit_button.draw(screen)
        
        # --- VẼ NỘI DUNG TÙY THEO STATE ---
        if self.state == 'entering':
            # Vẽ tiêu đề
            title_text = self.title_font.render("Nhập 2 đáp án", True, BLACK)
            title_rect = title_text.get_rect(center=(SCREEN_WIDTH // 2, 150))
            screen.blit(title_text, title_rect)
            
        elif self.state == 'feedback':
            # 1. Vẽ "ĐÚNG!" hoặc "SAI RỒI!"
            feedback_str = ""
            feedback_color = BLACK
            
            if self.is_correct:
                feedback_str = "ĐÚNG!"
                feedback_color = GREEN
            else:
                feedback_str = "SAI RỒI!"
                feedback_color = RED
                
            feedback_text = self.feedback_font.render(feedback_str, True, feedback_color)
            feedback_rect = feedback_text.get_rect(center=(SCREEN_WIDTH // 2, 150))
            screen.blit(feedback_text, feedback_rect)
            
            # 2. Vẽ đáp án đúng
            for i in range(len(self.input_boxes)):
                box = self.input_boxes[i]
                answer_str = f"Đáp án {self.rules_labels[i]}: {self.correct_answers_str[i]}"
                
                answer_text = self.answer_font.render(answer_str, True, BLACK)
                # Vẽ đáp án đúng bên cạnh ô input
                answer_rect = answer_text.get_rect(
                    midleft=(box.rect.right + 20, box.rect.centery)
                )
                screen.blit(answer_text, answer_rect)
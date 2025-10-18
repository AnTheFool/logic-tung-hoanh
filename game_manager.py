# game_manager.py
# (Đã cập nhật logic submit/check)

import pygame
import sys
import random
from utils.constants import *

# Import TẤT CẢ các file logic
from logic.addition import gen_progression
from logic.multiplication import gen_exponentials
from logic.fibonacci import gen_fibonacci
from logic.tribonacci import generate_tribonacci_sequence
from logic.three_a_two_b import generate_3a_2b_sequence
from logic.two_a_three_b import generate_2a_3b_sequence

# Import các Scene
from scenes.gameplay_scene import GameplayScene
from scenes.briefing_scene import BriefingScene 
from scenes.answer_scene import AnswerScene
from scenes.result_scene import ResultScene


class GameManager:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption(GAME_TITLE)
        self.clock = pygame.time.Clock()
        self.running = True
        
        self.scenes = [] 
        
        # Danh sách 6 hàm tạo quy luật
        self.rule_generators = [
            gen_progression,
            gen_exponentials,
            gen_fibonacci,
            generate_tribonacci_sequence,
            generate_3a_2b_sequence,
            generate_2a_3b_sequence
        ]
        
        # --- Logic game ---
        self.current_mode = 1
        self.total_time = 0
        self.current_mode_data = {} # Sẽ lưu data (rules, colors, answers)
        self.mode_start_time = 0
        self.briefing_rules_info = []
        self.total_score = 0

    def get_active_scene(self):
        if self.scenes:
            return self.scenes[-1]
        return None

    def push_scene(self, scene):
        self.scenes.append(scene)

    def pop_scene(self):
        if self.scenes:
            self.scenes.pop()
            
    def set_scene(self, scene):
        """Xóa tất cả scene cũ và đặt scene mới này làm scene duy nhất."""
        self.scenes = [scene]

    def start_game(self, restart = False):
        """Bắt đầu game (hoặc bắt đầu mode đầu tiên)."""
        if restart:
            # Reset lại game
            self.current_mode = 1
            self.total_time = 0
            self.current_mode_data = {}
            self.total_score = 0
        
        self.load_mode(self.current_mode)

    def load_mode(self, mode_number):
        """Tạo tất cả data cho một mode VÀ CHỌN 2 VÍ DỤ ĐỀ BÀI."""
        print(f"--- Đang tải Mode {mode_number} ---")
        
        # 1. Lấy cài đặt
        difficulty = MODE_DIFFICULTIES[mode_number - 1]
        speed = MODE_SPEEDS[mode_number - 1]
        h_colors = random.sample(PALETTE, 6)
        v_colors = random.sample(PALETTE, 5)
        
        # 3. Tạo data quy luật và đáp án
        vertical_rules_data = []
        horizontal_rules_data = []

        all_rules_pool = []
        # 2. Tạo 6 quy luật DỌC
        for i in range(NUM_H_OBJECTS):
            func = random.choice(self.rule_generators)
            data = func(difficulty=difficulty, length=NUM_ROWS)
            vertical_rules_data.append(data['sequence'])
            
            # Thêm vào "bể"
            all_rules_pool.append({
                'type': 'horizontal', # (Quy luật DỌC dùng cho đối tượng NGANG)
                'label': f"Ngang {i+1}", # Nhãn cho AnswerScene
                'color': h_colors[i],
                'width': H_OBJ_WIDTH,
                'height': H_OBJ_HEIGHT,
                'answer': data['missing_value'] # Lưu đáp án
            })

        # 3. Tạo 5 quy luật NGANG
        for i in range(NUM_COLS):
            func = random.choice(self.rule_generators)
            data = func(difficulty=difficulty, length=NUM_V_OBJECTS)
            horizontal_rules_data.append(data['sequence'])
            
            # Thêm vào "bể"
            all_rules_pool.append({
                'type': 'vertical', # (Quy luật NGANG dùng cho đối tượng DỌC)
                'label': f"Dọc {i+1}", # Nhãn cho AnswerScene
                'color': v_colors[i],
                'width': V_OBJ_WIDTH,
                'height': V_OBJ_HEIGHT,
                'answer': data['missing_value'] # Lưu đáp án
            })

        # 4. Lưu data cho GameplayScene
        self.current_mode_data = {
            "mode": mode_number, "speed": speed,
            "h_colors": h_colors, "v_colors": v_colors,
            "vertical_rules_data": vertical_rules_data,
            "horizontal_rules_data": horizontal_rules_data
        }

        # 5. --- CHỌN 2 QUY LUẬT ĐỀ BÀI ---
        self.briefing_rules_info = random.sample(all_rules_pool, 2)
        
        print(f"[GameManager] 2 quy luật đề bài là: {self.briefing_rules_info[0]['label']} và {self.briefing_rules_info[1]['label']}")
        print(f"  -> Đáp án: {[r['answer'] for r in self.briefing_rules_info]}")

        # 6. Bắt đầu bằng BriefingScene
        briefing_scene = BriefingScene(self, self.current_mode, self.briefing_rules_info)
        self.set_scene(briefing_scene)

    def start_gameplay(self):
        """Được gọi bởi BriefingScene để bắt đầu Gameplay."""
        game_scene = GameplayScene(self, self.current_mode_data)
        self.set_scene(game_scene)
        self.mode_start_time = pygame.time.get_ticks()

    def go_to_answer(self):
        new_scene = AnswerScene(self, self.briefing_rules_info)
        self.push_scene(new_scene)

    # --- HÀM 1: ĐÃ SỬA ---
    def check_answers(self, user_answers):
        """
        Kiểm tra 2 đáp án, tính điểm, VÀ TRẢ VỀ kết quả.
        (Được gọi bởi AnswerScene)
        """
        
        # Lấy 2 đáp án đúng (dưới dạng chuỗi)
        correct_answers_str = [str(rule['answer']) for rule in self.briefing_rules_info]
        
        print(f"Người chơi nhập: {user_answers}")
        print(f"Đáp án đúng:   {correct_answers_str}")

        is_correct = (user_answers == correct_answers_str)

        # 1. Kiểm tra & Tính điểm
        if is_correct:
            print("ĐÁP ÁN ĐÚNG!")
            self.total_score += 1 # Tăng điểm
            
            # Chỉ tính thời gian nếu trả lời đúng
            time_taken = (pygame.time.get_ticks() - self.mode_start_time) // 1000
            self.total_time += time_taken
            print(f"Mode time: {time_taken}s | Total time: {self.total_time}s")
        else:
            print("ĐÁP ÁN SAI!")
        
        # 2. Trả kết quả về cho AnswerScene
        return {
            'correct': is_correct,
            'correct_answers': correct_answers_str
        }

    # --- HÀM 2: HÀM MỚI ---
    def proceed_to_next_mode(self):
        """
        Được gọi bởi AnswerScene SAU KHI hiển thị feedback.
        Chỉ làm nhiệm vụ chuyển mode.
        """
        
        # 1. Pop AnswerScene
        self.pop_scene() 
        
        # 2. Chuyển sang mode tiếp theo
        self.next_mode() # (next_mode sẽ pop GameplayScene)

    def next_mode(self):
        """Chuyển sang mode tiếp theo hoặc màn hình kết quả."""
        print(f"Hoàn thành mode {self.current_mode}")
        
        # Pop GameplayScene cũ
        self.pop_scene() 
        
        self.current_mode += 1
        
        if self.current_mode > 5:
            # ĐÃ HOÀN THÀNH 5 MODE
            print("ĐÃ CHIẾN THẮNG GAME!")
            self.set_scene(ResultScene(self, self.total_score, self.total_time))
        else:
            # Tải mode tiếp theo
            self.load_mode(self.current_mode)
            
    def run(self):
        """Vòng lặp game chính (game loop)."""
        while self.running:
            events = pygame.event.get()
            
            for event in events:
                if event.type == pygame.QUIT:
                    self.running = False
            
            active_scene = self.get_active_scene()
            
            if active_scene:
                active_scene.handle_events(events)
                active_scene.update()
                active_scene.draw(self.screen)
            
            pygame.display.flip()
            self.clock.tick(FPS)
        
        pygame.quit()
        sys.exit()
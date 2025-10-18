import pygame

from scenes.base_scene import BaseScene
from utils.constants import *
from objects.button import Button

class MenuScene(BaseScene):
    def __init__(self, game_manager):
        super().__init__(game_manager)

        self.title_font = pygame.font.Font(FONT_PATH, 60)

        # Create START button
        button_width = 250
        button_height = 70
        button_x = (SCREEN_WIDTH - button_width) // 2
        button_y = (SCREEN_HEIGHT - button_height) // 2

        self.start_button = Button(
            x = button_x,
            y = button_y,
            width = button_width,
            height = button_height,
            text = "BẮT ĐẦU",
            color = RED,
            text_color = WHITE,
            font_size = 50
        )

    def handle_events(self, events):
        for event in events:
            if self.start_button.handle_event(event):
                # Chuyển sang scene chơi game
                self.game_manager.start_game()
                break

    def update(self):
        pass

    def draw(self, screen):
        screen.fill(WHITE)

        # Draw title
        title_text = self.title_font.render(GAME_TITLE, True, BLACK)
        title_rect = title_text.get_rect(center = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 3))
        screen.blit(title_text, title_rect)

        # Draw start button
        self.start_button.draw(screen)
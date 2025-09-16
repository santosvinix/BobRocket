import pygame
import os
import sys
from Const import WIN_WIDTH, C_WHITE, C_ORANGE

# Base path for assets
if hasattr(sys, "frozen"):
    BASE_PATH = os.path.dirname(sys.executable)
else:
    BASE_PATH = os.path.dirname(os.path.abspath(__file__))

ASSET_PATH = os.path.abspath(os.path.join(BASE_PATH, "asset"))


class Menu:
    def __init__(self, window):
        self.window = window

        # Background loader
        bg_path = os.path.join(ASSET_PATH, 'Saturn_bg.png')
        self.surf = pygame.image.load(bg_path).convert()
        self.rect = self.surf.get_rect(topleft=(0, 0))

        # Font loader
        pygame.font.init()
        self.font_title = pygame.font.SysFont("Courier New", 80, bold=True)
        self.font_button = pygame.font.SysFont("Courier New", 50, bold=True)

        # Music loader
        music_path = os.path.join(ASSET_PATH, 'Menu.mp3')
        if os.path.exists(music_path):
            pygame.mixer.music.load(music_path)
            pygame.mixer.music.play(-1)

    def draw(self):
        # Base rectangle
        self.window.blit(self.surf, self.rect)

        # Tittle
        title_surf = self.font_title.render("Bob Rocket", True, C_WHITE)
        title_rect = title_surf.get_rect(center=(WIN_WIDTH // 2, 150))
        self.window.blit(title_surf, title_rect)

        # Start button loader
        return self.draw_start_button()

    def draw_start_button(self):
        text = "Start"
        text_surf = self.font_button.render(text, True, C_WHITE)
        width = text_surf.get_width() + 40
        height = text_surf.get_height() + 20
        x = (WIN_WIDTH - width) // 2
        y = 400

        mouse_pos = pygame.mouse.get_pos()
        mouse_pressed = pygame.mouse.get_pressed()

        rect = pygame.Rect(x, y, width, height)

        # Hover effects for the Start's button
        if rect.collidepoint(mouse_pos):
            color = tuple(min(c + 50, 255) for c in C_ORANGE)
            if mouse_pressed[0]:
                return True
        else:
            color = C_ORANGE

        pygame.draw.rect(self.window, color, rect)
        pygame.draw.rect(self.window, (0, 0, 0), rect, 3)
        self.window.blit(text_surf, (x + 20, y + 10))

        return False


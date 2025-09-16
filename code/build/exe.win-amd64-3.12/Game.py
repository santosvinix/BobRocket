import pygame
import os
import sys
import random
from Const import WIN_WIDTH, WIN_HEIGHT, GRAVITY, C_WHITE, C_ORANGE, C_BLACK, PIPE_GAP, PIPE_DISTANCE
from Menu import Menu

# Base path for assets
if hasattr(sys, "frozen"):
    BASE_PATH = os.path.dirname(sys.executable)
else:
    BASE_PATH = os.path.dirname(os.path.abspath(__file__))

ASSET_PATH = os.path.abspath(os.path.join(BASE_PATH, "asset"))


class Game:
    def __init__(self, window):
        self.window = window
        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont("Courier New", 50, bold=True)

        # Game state
        self.in_play = False

        # Bob config
        print("ASSET_PATH = ", ASSET_PATH)
        print("Caminho bob2.png = ", os.path.join(ASSET_PATH, "bob2.png"))
        self.bob_img = pygame.image.load(os.path.join(ASSET_PATH, "bob2.png"))
        self.bob_pos = [100, 100]
        self.bob_width = 15
        self.bob_height = 23
        self.vertical_speed = 0

        # Pipes config
        self.pipe_img_top = pygame.image.load(os.path.join(ASSET_PATH, "Pipe_Sky.png"))
        self.pipe_img_bottom = pygame.image.load(os.path.join(ASSET_PATH, "Pipe_Ground.png"))
        self.pipe_img_top = pygame.transform.scale(self.pipe_img_top, (80, 400))
        self.pipe_img_bottom = pygame.transform.scale(self.pipe_img_bottom, (80, 400))
        self.pipes = self.generate_pipes()

        # Background config
        self.background = pygame.image.load(os.path.join(ASSET_PATH, "Saturn_bg.png"))
        self.background = pygame.transform.scale(self.background, (WIN_WIDTH, WIN_HEIGHT))

        # Score config
        self.score = 0
        self.passed_pipe = False

        # Menu loader
        self.menu = Menu(self.window)

    def generate_pipes(self):
        pipes = []
        start_x = 400
        for i in range(5):
            height = random.randint(200, 500)
            pipes.append([start_x + i * 300, height, False])
        return pipes

    def reset_game(self):
        self.bob_pos = [100, 100]
        self.vertical_speed = 0
        self.score = 0
        self.passed_pipe = False
        self.pipes = self.generate_pipes()
        self.in_play = True

    def update(self):
        if not self.in_play:
            return

        # Gravity
        self.vertical_speed += GRAVITY / 15
        self.bob_pos[1] += self.vertical_speed

        # Move pipes
        for pipe in self.pipes:
            pipe[0] -= 3
        if self.pipes[0][0] < -50:
            self.pipes.pop(0)
            new_x = self.pipes[-1][0] + 300
            new_height = random.randint(200, 500)
            self.pipes.append([new_x, new_height, False])

        # Collision
        self.check_collision()

        # Score
        self.check_score()

    def check_collision(self):
        for x, h, _ in self.pipes:
            pipe_rect = pygame.Rect(x, h, self.pipe_img_bottom.get_width(), self.pipe_img_bottom.get_height())
            pipe_usd_rect = pygame.Rect(
                x,
                h - self.pipe_img_top.get_height() - PIPE_GAP,
                self.pipe_img_top.get_width(),
                self.pipe_img_top.get_height()
            )
            bob_rect = pygame.Rect(self.bob_pos[0], self.bob_pos[1], self.bob_width, self.bob_height)

            if bob_rect.colliderect(pipe_rect) or bob_rect.colliderect(pipe_usd_rect):
                self.in_play = False

        if self.bob_pos[1] > WIN_HEIGHT:
            self.in_play = False

    def check_score(self):
        bob_center = self.bob_pos[0] + self.bob_width // 2
        for pipe in self.pipes:
            x, h, scored = pipe
            pipe_center = x + self.pipe_img_bottom.get_width() // 2

            if not scored and bob_center > pipe_center:
                self.score += 1
                pipe[2] = True

    def handle_event(self, event):
        if self.in_play and event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            self.vertical_speed = -10

    def draw(self):
        self.window.blit(self.background, (0, 0))

        if self.in_play:
            # Draw pipes
            for x, h, _ in self.pipes:
                self.window.blit(self.pipe_img_bottom, (x, h))
                self.window.blit(self.pipe_img_top, (x, h - self.pipe_img_top.get_height() - PIPE_GAP))

            # Draw Bob
            self.window.blit(self.bob_img, (self.bob_pos[0], self.bob_pos[1]))

            # Draw score
            self.draw_score()
        else:
            # Draw menu
            start_clicked = self.menu.draw()
            if start_clicked:
                self.reset_game()

    def draw_score(self):
        text = self.font.render(str(self.score), True, C_WHITE)
        x = WIN_WIDTH - 100
        y = 50
        self.window.blit(text, (x, y))

    def run(self):
        running = True
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                else:
                    self.handle_event(event)

            self.update()
            self.draw()

            pygame.display.flip()
            self.clock.tick(60)

        pygame.quit()

import pygame
from Const import WIN_WIDTH, WIN_HEIGHT
from Game import Game

pygame.init()
window = pygame.display.set_mode((WIN_WIDTH, WIN_HEIGHT))
pygame.display.set_caption("Bob Rocket")

game = Game(window)
game.run()

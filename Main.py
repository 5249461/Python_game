# Example file showing a circle moving on screen
import pygame
import Code.Entity as entity
import Code.HUD as HUD
from Code.State.State import State
# pygame setup
pygame.init()
screen = pygame.display.set_mode((1920 , 1080))
clock = pygame.time.Clock()
running = True
dt = 0
score = 0
print(pygame.key.get_repeat())
player = entity.Player()
hud = HUD.hud(str(score))
enemy_handler = entity.EnemyHandler()
state: State
while running:
    dt = clock.tick(60) / 1000
    # fill the screen with a color to wipe away anything from last frame
    screen.fill("gray")

pygame.quit()

# Example file showing a circle moving on screen
import pygame
import Code.Entity as entity
import Code.hud.HUD as HUD
from Code.State import State, Start, Game, StateHandler
# pygame setup
pygame.init()
screen = pygame.display.set_mode((1920 , 1080))
clock = pygame.time.Clock()
dt = 0
global current_state 

def change(state: State):
    current_state = state



while State.Running:
    dt = clock.tick(60) / 1000
    # fill the screen with a color to wipe away anything from last frame

    screen.fill("gray")
    StateHandler.state.process(screen,dt)


pygame.quit()

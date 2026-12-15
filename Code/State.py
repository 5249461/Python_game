from abc import ABC, abstractmethod
from typing import Callable
import pygame
import Code.hud.HUD as HUD
import Code.Entity as entity
from Code.hud.colour import Colour
import Code.hud.shape as shape

class State(ABC):
    Running = True
    @abstractmethod
    def process(self,screen: pygame.Surface, dt: float):
        pass

class StateHandler:
    
    @staticmethod
    def change_state(state: State):
        StateHandler.state = state

class Game(State):
    def __init__(self):
        self.player = entity.Player()
        self.enemy_handler = entity.EnemyHandler()
        self.score = HUD.Score()

    def process(self, screen, dt, ):

        # poll for events
        # pygame.QUIT event means the user clicked X to close your window
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                State.Running = False
            if event.type == pygame.QUIT:
                State.Running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_x:
                    State.Running = False
                self.player.process_input(event)


        
        self.player.process(screen,dt )
        self.score.hud.render(screen)
        self.enemy_handler.process(screen, dt)

        # flip() the display to put your work on screen
        pygame.display.flip()

        # limits FPS to 60
        # dt is delta time in seconds since last frame, used for framerate-
        # independent physics.
        self.score.number += int(1000*dt)
        self.score.update()


def click():
    StateHandler.change_state(Game())

class Start(State):
    def __init__(self,):
        self.buttons = [shape.Rect(300,100, click)]

    def process(self, screen: pygame.Surface, dt: float, ):
        mouse = pygame.mouse.get_pos()
        mouse_clicked = False

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                State.Running = False
            if event.type == pygame.QUIT:
                State.Running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_x:
                    State.Running = False
            elif event.type == pygame.MOUSEBUTTONDOWN:
                mouse_clicked = True

        for button in self.buttons:
            if button.in_bounds(mouse):
                button.colour = Colour.BLUE
                if mouse_clicked:
                    button.updateCallable()
            else:
                button.colour = Colour.WHITE
            button.draw(screen)
        pygame.display.flip()


    
    
        

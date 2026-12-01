import pygame
import Code.Entity as entity
import Code.HUD as HUD
from Code.State.State import State


class Game(State):
    def __init__(self):
        self.player = entity.Player()
        self.enemy_handler = entity.EnemyHandler()
        self.score = HUD.Score()

    def process(self, screen, clock, dt):

        # poll for events
        # pygame.QUIT event means the user clicked X to close your window
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_x:
                    running = False
                self.player.process_input(event)


        
        self.player.process(screen,dt )
        self.score.hud.render(screen)
        self.enemy_handler.process(screen, dt)

        # flip() the display to put your work on screen
        pygame.display.flip()

        # limits FPS to 60
        # dt is delta time in seconds since last frame, used for framerate-
        # independent physics.
        self.score += int(1000*dt)
        self.score.update(str(score))

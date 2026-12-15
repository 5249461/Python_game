from abc import ABC, abstractmethod
from typing import Callable, Tuple
import pygame

from Code.hud.colour import Colour


class Shape(ABC):

    @abstractmethod
    def draw(self, screen:pygame.Surface):
        pass


class Rect(Shape):
    def __init__(self, width, height, on_click: Callable, state = None, position: pygame.Vector2 = pygame.Vector2(960,540), colour = Colour.WHITE, ) -> None:
        self.width = width
        self.height = height
        self.colour = colour
        self.position = position
        self.on_click = on_click
        self.state = state

    def draw(self, screen: pygame.Surface):
        pygame.draw.rect(screen, self.colour, [self.position.x - (self.width/2), self.position.y - (self.height/2), self.width, self.height])

    def in_bounds(self, mouse_pos: Tuple[int,int]):
        return self.position.x-(self.width/2) <= mouse_pos[0] <= (self.position.x + self.width/2) and self.position.y-(self.height/2) <= mouse_pos[1] <= (self.position.y + self.height/2)

    def updateCallable(self):
        self.on_click(self.state)


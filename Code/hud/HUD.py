from abc import ABC

import pygame

from Code.Vector2Int import Vector2I
from Code.hud.colour import Colour




class Text:

    @staticmethod
    def toString(text) -> str:
        return str(text)
    
    @staticmethod
    def pad_left_with_0(text) -> str:
        return text.rjust(6, "0")

    def __init__(self, start_text: str, position: Vector2I, shape = None, callable = toString):
        font = pygame.font.Font("freesansbold.ttf", 32)
        self.font = font
        text = font.render(callable(start_text), True, Colour.WHITE)
        self.text = text
        text_rect = text.get_rect()
        self.text_rect = text_rect
        self.text_rect.topleft = (position.x, position.y)

    def render(self, display: pygame.Surface):
        display.blit(self.text, self.text_rect)

    def update(self,text:str):
        self.text = self.font.render(text.rjust(6, "0"), True, Colour.WHITE)

PADDING = 25
class Score:
    def __init__(self):
        self.number = 0 
        self.hud = Text("0", Vector2I(25,25),Text.pad_left_with_0)

    def update(self):
        self.hud.update(str(self.number))



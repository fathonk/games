import pygame
from dataclasses import dataclass, field
from elements.paddle import Paddle

@dataclass
class Player:
    """class to encasulate paddle, player name, score..."""
    name:  str
    paddle: Paddle
    score:  int = 0

    def draw(self, screen: pygame.Surface) -> None:
        # TODO: draw score
        self.paddle.draw(screen)
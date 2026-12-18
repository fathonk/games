import pygame
from dataclasses import dataclass, field
from elements.paddle import Paddle

@dataclass
class Player:
    """class to encasulate paddle, player name, score..."""
    name:  str
    paddle: Paddle
    score:  int = 0


    def move_up(self) -> None:
        self.paddle.move_up()
    
    def move_down(self) -> None:
        self.paddle.move_down()

    def stop(self) -> None:
        self.paddle.stop()

    def score_point(self) -> None:
        self.score += 1

    def update(self, board_height: float) -> None:
        self.paddle.update_pos(board_height)

    def get_rect(self) -> pygame.Rect:
        return self.paddle.get_rect()

    def get_paddle_pos(self) -> tuple[float, float]:
        return self.paddle.get_pos()

    def get_paddle_height(self) -> float:
        return self.paddle.get_height()

    def draw(self, screen: pygame.Surface) -> None:
        # TODO: draw score
        self.paddle.draw(screen)
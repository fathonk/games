import pygame
from dataclasses import dataclass, field
from elements.types_pong import Direction

@dataclass
class Paddle():
    """paddle for Pong game provides position as well as fucntions to update position and draw the object"""
    pos_x     : float
    pos_y     : float
    height    : float
    color     : tuple[int, int, int]
    speed     : float = 5
    width     : int = 10
    direction : Direction = Direction.DIRECTION_NONE

    def set_direction(self, direction: Direction) -> None:
        self.direction = direction

    def move_up(self) -> None:
        self.direction = Direction.DIRECTION_UP

    def move_down(self) -> None:
        self.direction = Direction.DIRECTION_DOWN

    def stop(self) -> None:
        self.direction = Direction.DIRECTION_NONE
    
    def update_pos(self, board_height: float) -> None:
        """update position of paddle according to user input"""
        if self.direction == Direction.DIRECTION_UP:
            self.pos_y = max(self.height/2, self.pos_y - self.speed)
            return
        elif self.direction == Direction.DIRECTION_DOWN:
            self.pos_y = min(board_height-self.height/2, self.pos_y + self.speed)
            return

    def get_rect(self) -> pygame.Rect:
        return pygame.Rect(self.pos_x-self.width/2, self.pos_y-self.height/2, self.width , self.height)

    def get_pos(self) -> tuple[float, float]:
        return (self.pos_x, self.pos_y)
    
    def get_height(self) -> float:
        return self.height
    
    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.rect(screen, self.color, self.get_rect())
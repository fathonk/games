"""class for ball in Pong"""

import pygame
import random
from dataclasses import dataclass, field
from math import sin, cos, pi, degrees
from elements.types_pong import MissType

@dataclass
class Ball:
    """class or Pong ball, provides position, moving direction and speed as well as fucntions to update position and draw the object"""
   
    pos_x   : float
    pos_y   : float
    speed   : float
    size    : float
    color   : tuple[int, int, int]
    __angle : float = field(init=False)

    def __post_init__(self):
         self.__set_random_angle()

    def reset(self, pos_x: float, pos_y:float, speed: float) -> None:
        """resets the ball to given position with given speed and random angle"""
        self.pos_x = pos_x
        self.pos_y = pos_y
        self.speed = speed
        self.__set_random_angle()

    def get_miss(self, board_width: float) -> MissType:
     
        """check and reort if and where the ball has left the board""" 
        if self.pos_x <= 0:
            return MissType.MISS_LEFT
        elif self.pos_x >=board_width:
            return MissType.MISS_RIGHT
        else:
            return MissType.MISS_NONE

    def update_pos(self, board_height: float) -> None:
        """update position of ball according to angle and speed and change angle in case of collision with ceiling or floor"""
        self.pos_x += self.speed*cos(self.__angle)
        self.pos_y -= self.speed*sin(self.__angle)


        if self.pos_y <= 0+self.size/2:
            self.pos_y = self.size/2
            self.__angle = -self.__angle

        if self.pos_y >= board_height-self.size/2:
            self.pos_y = board_height-self.size/2
            self.__angle = -self.__angle

    def bounce_from_paddle(self) -> None:
        # self.__angle = -(self.__angle-pi/2) + pi/2
        self.__angle = pi - self.__angle

    def bounce_from_paddle_alt(self, paddle_pos: tuple[float, float], paddle_height: float) -> None:
        
        rel_pos = (paddle_pos[1] - self.pos_y) / (paddle_height / 2)
        rel_pos = max(-1.0, min(1.0, rel_pos))
        max_bounce_angle = pi / 3


        
        # self.__angle = self.__angle + pi
        # ball goes left to right
        if cos(self.__angle) > 0:
            print(f"flying angle: {degrees(self.__angle)}, relative pos: {rel_pos}  ball goes left to right")
            
            self.__angle = pi - (rel_pos * max_bounce_angle)
            print(f"flying angle: {degrees(self.__angle)}")
        #ball goes right to left
        else:
            print(f"flying angle: {degrees(self.__angle)}, relative pos: {rel_pos}  ball goes left to right")
            self.__angle =  rel_pos * max_bounce_angle
            print(f"flying angle: {degrees(self.__angle)}")

    def get_rect(self) -> pygame.Rect:
        return pygame.Rect(self.pos_x-self.size/2, self.pos_y-self.size/2, self.size, self.size)
    
    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.ellipse(screen, self.color, self.get_rect())
    
    def __set_random_angle(self) -> None:
        """sets an angle for the ball either in [-45°, 45°] or [135°, 205°]"""
        self.__angle = random.uniform(-pi/12, pi/12) + random.randint(0,1)*pi

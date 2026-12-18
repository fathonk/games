"""classes for game Pong"""
import pygame
from elements.types import Direction, MissType
from elements.ball import Ball
from elements.paddle import Paddle
from elements.player import Player

class Pong:
    """provides fucntinality for game pong"""

    """Constants"""
    BOARD_WIDTH  = 640
    BOARD_HEIGHT = 480
    BALL_SIZE    = 20
    BALL_SPEED   = 4

    PADDLE_SIZE  = 60
    PLAYER_1_X   = 20
    PLAYER_2_X   = BOARD_WIDTH -PLAYER_1_X

    FRAME_RATE   = 60

    ORANGE  = ( 0xFF, 0x8C, 0)
    RED     = ( 0xFF, 0, 0)
    GREEN   = ( 0, 0xFF, 0)
    BLUE    = ( 0, 0, 0xFF)
    BLACK   = ( 0, 0, 0)
    WHITE   = ( 0xFF, 0xFF, 0xFF)

    def __init__(self):
        pygame.display.set_caption("Pong")
        self.active = True
        self.screen = pygame.display.set_mode((self.BOARD_WIDTH, self.BOARD_HEIGHT))
        self.screen.fill(self.BLACK)
        self.clock  = pygame.time.Clock()
        self.events = []
        self.ball = Ball(self.BOARD_WIDTH/2, self.BOARD_HEIGHT/2, self.BALL_SPEED, self.BALL_SIZE, self.WHITE)
        paddle_1 = Paddle(self.PLAYER_1_X, self.BOARD_HEIGHT/2, self.PADDLE_SIZE, self.WHITE)
        paddle_2 = Paddle(self.PLAYER_2_X, self.BOARD_HEIGHT/2, self.PADDLE_SIZE, self.WHITE)
        self.player1 = Player("Player_1", paddle_1)
        self.player2 = Player("Player_2", paddle_2)


    def get_events(self):  
        self.events = pygame.event.get()
       
    def handle_events(self):
        for event in self.events:
            if event.type == pygame.QUIT:
                self.active = False
                break
            elif event.type == pygame.KEYDOWN:
                # escape to end game
                if event.key == pygame.K_ESCAPE:
                    self.active = False
                    break
                # actual steering - set movement direction - position update is executed separately
                if event.key == pygame.K_UP:
                    self.player2.paddle.set_direction(Direction.DIRECTION_UP)
                if event.key == pygame.K_DOWN:
                    self.player2.paddle.set_direction(Direction.DIRECTION_DOWN)
                if event.key == pygame.K_w:
                    self.player1.paddle.set_direction(Direction.DIRECTION_UP)
                if event.key == pygame.K_s:
                    self.player1.paddle.set_direction(Direction.DIRECTION_DOWN)

            elif event.type == pygame.KEYUP:
                if event.key in [pygame.K_UP, pygame.K_DOWN]:
                    self.player2.paddle.set_direction(Direction.DIRECTION_NONE)
                if event.key in [pygame.K_w, pygame.K_s]:
                    self.player1.paddle.set_direction(Direction.DIRECTION_NONE)
            
    def update_positions(self) -> None:
        self.ball.update_pos(self.BOARD_HEIGHT)
        self.player1.paddle.update_pos(self.BOARD_HEIGHT)
        self.player2.paddle.update_pos(self.BOARD_HEIGHT)

    def check_collision(self):
        rect_ball      = self.ball.get_rect()
        rect_player_1 = self.player1.paddle.get_rect()
        rect_player_2 = self.player2.paddle.get_rect()

        if rect_player_1.colliderect(rect_ball) or rect_player_2.colliderect(rect_ball):
            # print(f"touching player: changing angle")
            self.ball.return_to_opponent()
            
    def set_score(self):
        if self.ball.get_miss(self.BOARD_WIDTH) == MissType.MISS_LEFT:
            # print("player 1 has missed the ball")
            self.player2.score += 1
            self.ball.reset(self.BOARD_WIDTH/2, self.BOARD_HEIGHT/2, 4)
            return
        
        elif self.ball.get_miss(self.BOARD_WIDTH) == MissType.MISS_RIGHT:
            print("player 2 has missed the ball")
            self.player1.score += 1
            self.ball.reset(self.BOARD_WIDTH/2, self.BOARD_HEIGHT/2, 4)
            return
        else:
            return
    
    def draw (self) -> None:
        self.draw_board()
        self.ball.draw(self.screen)
        self.player1.draw(self.screen)
        self.player2.draw(self.screen)

    def draw_board(self) -> None:
        self.screen.fill(self.BLACK)
        pygame.draw.line(self.screen, self.WHITE, (self.BOARD_WIDTH/2, 0), (self.BOARD_WIDTH/2, self.BOARD_HEIGHT))
    
    def run(self):
        
        while self.active:
            # collect user input
            self.get_events()

            # game logic, i.e. set position of figures, derive movements
            self.handle_events()
            self.update_positions()
            self.check_collision()
            self.set_score()

            # draw board(clear first)
            self.draw()

            # refresh window
            pygame.display.flip()
            self.clock.tick(self.FRAME_RATE)

if __name__ == "__main__":
    pygame.init()
    game = Pong()
    game.run()
    pygame.quit()
    quit()

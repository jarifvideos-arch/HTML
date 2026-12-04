import math
import random
import pygame

SCREEN_WIDTH=800
SCREEN_HEIGHT=500

PLAYER_START_X=370
PLAYER_START_Y=380

ENEMY_START_Y_MIN=50
ENEMY_START_Y_MAX=150

ENEMY_SPEED_X=4
ENEMY_SPEED_Y=4

BULLET_SPEED_Y=10

COLISSION_DISTANCE=27

pygame.init()

screen=pygame.display.set_mode((SCREEN_WIDTH,SCREEN_HEIGHT))

BACKGROIUND=pygame.image.load('background.jpeg')

pygame.display.set_caption("Space Invader")
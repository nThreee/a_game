from pyray import *
from raylib import *
from random import randint, uniform, choice, random
from os.path import join

WINDOW_WIDTH, WINDOW_HEIGHT = 700, 1000
BG_COLOR = (250,250,255,255)
START_POS = Vector2(300, 800)
VEHICLE_SPEED_RANGE = [150, 500]
import pygame as pg
from vec2 import *

pg.init()
res = Vec2(320,240)
scr = pg.display.set_mode(res.mult(3).tupld(),vsync=1,flags=pg.DOUBLEBUF)
sas = pg.Surface(res.tupld())

WHITE = (255,255,255)
BLACK = (0,0,0)

def load_im(x):
    return pg.image.load(x).convert_alpha()

def sum(a: Vec2, b: Vec2):
    return Vec2(a.x+b.x,a.y+b.y)
def mult(a: Vec2, b: Vec2):
    return Vec2(a.x*b.x,a.y*b.y)
def mult(a: Vec2, b: float|int):
    return Vec2(a.x*b,a.y*b)
def clamp(value: float|int,minumum: float|int,maximum: float|int):
    return min(max(value,minumum),maximum)
def lerp(prev: Vec2,next: Vec2, weight: float):
    return Vec2(
        prev.x*(1-weight) + (next.x*weight),
        prev.y*(1-weight) + (next.y*weight)
    )
def lerf(prev: float,next: float, weight: float):
    return prev*(1-weight) + (next*weight)
def sign(a):
    match(a):
        case 0:
            return 0
        case _:
            return 2*(int(a>0)-0.5)

steps_channel = pg.mixer.find_channel()
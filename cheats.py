from vec2 import *
from map import Wall

def give_all_keys(wld):
    for i in range(3):
        wld.set_key_state(i,True)
def regen_map(wld,pl):
    wld.mapreg(wld.size,wld.level,pl)
def give_axes(pl):
    pl.axes += 10
def break_all_walls(wld):
    for y in range(wld.size.y):
        for x in range(wld.size.x):
            if isinstance(wld.get_block(Vec2(x,y)),Wall):
                wld.set_block(Vec2(x,y),None)
import pygame as pg
from base import *

key_r = load_im("tex_ent/key_red.png")
key_g = load_im("tex_ent/key_green.png")
key_b = load_im("tex_ent/key_blue.png")
chest = load_im("tex_ent/chest.png")
chest_opened = load_im("tex_ent/chest_opened.png")
statue = load_im("tex_ent/statue.png")
tex_axe = load_im("tex_ent/axe.png")
spr_coin = load_im("tex_ent/coin.png")
def_npc = load_im("tex_ent/def_npc.png")
anvil = load_im("tex_ent/anvil.png")
spr_metal_scrap = load_im("tex_ent/metal_scrap.png")
spr_pit = load_im("tex_ent/pit.png")

texture = [[load_im("tex_block/wood_wall.png"),
            load_im("tex_block/exit.png"),
            load_im("tex_block/cobble_stone.png"),
            load_im("bg/background_1.png"),
            load_im("tex_ent/plank_piece.png"),
            load_im("tex_block/drawn_wall.png")],

            [load_im("tex_block/wood_wall.png"),
            load_im("tex_block/exit.png"),
            load_im("tex_block/cobble_stone.png"),
            load_im("bg/background_2.png"),
            load_im("tex_ent/plank_piece.png"),
            load_im("tex_block/drawn_wall.png")],

            [load_im("tex_block/wood_wall.png"),
            load_im("tex_block/exit.png"),
            load_im("tex_block/mandrill.png"),
            load_im("bg/background_3.png"),
            load_im("tex_ent/plank_piece.png"),
            load_im("tex_block/drawn_wall.png")],

            [load_im("tex_block/bloody_wall.png"),
            load_im("tex_block/bloody_exit.png"),
            load_im("tex_block/flesh.png"),
            load_im("bg/background_4.png"),
            load_im("tex_ent/eye_ball.png"),
            load_im("tex_block/drawn_bloody_wall.png")]
            ]

snd_kick_stone = pg.mixer.Sound("sfx/rock_kick.ogg")
snd_break_block = pg.mixer.Sound("sfx/block_break.ogg")
snd_door_open = pg.mixer.Sound("sfx/door_open.ogg")
snd_step = pg.mixer.Sound("sfx/step.ogg")
snd_scream = pg.mixer.Sound("sfx/scream.ogg")
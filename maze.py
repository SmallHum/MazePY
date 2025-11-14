import pygame as pg
from random import randint
import time

import cheats
from map import *
import raycast
from ui import Indicator, Button, UI, Text, Polzunok, u, Slot

world = Map(None)

player = Player(Vec2(1.5,1.5))

world.mapreg(Vec2(13,13),1,player)

delta = 1
fps = 30
fps_tick = 60

world.skybox = texture[0][3]
fullscreen = False
max_size = 16
infinite_render = False
running = 1
selected_entity = -1
keeper = 1
f1 = True
res_arr = [10,20,40,80,160,320]

created = False

ind_dict = {'frames':0,
            'level':1,
            'axes':2,
            'coins':3,
            'keys':4,
            'description':5,
            'inv':6
            }

uii = u()
uii.load_options()

back_butt = uii.options.element_list[0]
quit_butt = uii.options.element_list[1]
menu_text = uii.options.element_list[2]
sensivity_polz = uii.options.element_list[3]
sens_ind = uii.options.element_list[4]
res_polz = uii.options.element_list[5]
res_ind = uii.options.element_list[6]
fov_polz = uii.options.element_list[7]
fov_text = uii.options.element_list[8]
dist_polz = uii.options.element_list[9]
dist_text = uii.options.element_list[10]

player.sensivity = 0.2 + (sensivity_polz.polz_pos*2)
sens_ind.process(int(player.sensivity*10)/10)

raycast.lines = res_arr[min(int(res_polz.polz_pos*6),5)]
raycast.lines_list = [None]*raycast.lines
res_ind.process(raycast.lines)

raycast.fov = (90*fov_polz.polz_pos+30)*math.pi/180.0
raycast.block_height = (res.x/res.y)*math.tan(math.atan(1.5/(raycast.fov/2)))*40
fov_text.process(int(90*fov_polz.polz_pos+30))

max_size = int(4+(dist_polz.polz_pos*60))
dist_text.process(max_size)

transition = 16

pause_bg = pg.Surface(res.tupld())

pg.mouse.set_visible(False)
clock = pg.time.Clock()

for i in range(len(player.inventory.slots)):
    uii.hud.element_list[ind_dict["inv"]].add_el(Slot(None))

def repeat_key_press(keys):
    global max_size
    if keys[pg.K_F9]:
        cheats.give_axes(player)
def single_key_press(keys):
    global world, running, fullscreen, infinite_render, max_size, keeper, f1, sas, mp1, time_1, delta, pause_bg, scr, player, uii, created
    if keys[pg.K_ESCAPE]:
        running = 0
        pg.mouse.set_pos(res.mult(1.5).tupld())
        pg.mouse.set_visible(True)
        for i in uii.options.element_list:
            if isinstance(i,Button):
                i.pressed = False

        while running == 0:
            time_1 = pg.time.get_ticks()
            clock.tick(fps_tick)
            sas.blit(pause_bg,(0,0))
            for ev in pg.event.get():
                pass
            if back_butt.pressed:
                running = 1
                pg.mouse.set_visible(False)
                pg.mouse.set_pos(res.mult(0.5).tupld())
                mp1 = pg.mouse.get_pos()[0]
                uii.save_options()
            elif quit_butt.pressed:
                uii.save_options()
                pg.quit()
                exit()
            elif sensivity_polz.pressed:
                player.sensivity = 0.2 + (sensivity_polz.polz_pos*2)
                sens_ind.process(int(player.sensivity*10)/10)
            elif res_polz.pressed:
                raycast.lines = res_arr[min(int(res_polz.polz_pos*6),5)]
                raycast.lines_list = [None]*raycast.lines
                res_ind.process(raycast.lines)
            elif fov_polz.pressed:
                raycast.fov = (90*fov_polz.polz_pos+30)*math.pi/180.0
                raycast.block_height = (res.x/res.y)*math.tan(math.atan(1.5/(raycast.fov/2)))*40
                fov_text.process(int(90*fov_polz.polz_pos+30))
            elif dist_polz.pressed:
                max_size = int(4+(dist_polz.polz_pos*60))
                dist_text.process(max_size)
            
            mouse_rel_pos = [pg.mouse.get_pos()[0]/pg.display.get_window_size()[0]*(res.x*3),pg.mouse.get_pos()[1]/pg.display.get_window_size()[1]*(res.y*3)]

            for i in uii.options.element_list:
                if isinstance(i,Button):
                    i.process()
                    if i.collided(mouse_rel_pos):
                        i.focus()
                        if pg.mouse.get_pressed(3)[0]:
                            i.press()
                    else:
                        i.unfocus()
                elif isinstance(i,Polzunok):
                    i.process()
                    if i.collided(mouse_rel_pos) and pg.mouse.get_pressed(3)[0]:
                        i.pressed = True
                    elif not pg.mouse.get_pressed(3)[0]:
                        i.pressed = False
                    if i.pressed:
                        i.polz_pos = min(max(((mouse_rel_pos[0]*0.3333)-i.pos.x)/i.width,0),1)
            uii.options.render()
            scr.blit(pg.transform.scale(sas,(pg.display.get_window_size())),(0,0))
            pg.display.flip()
            delta = pg.time.get_ticks() - time_1
        
    if keys[pg.K_F5]:
        cheats.regen_map(world,player)
    if keys[pg.K_F6]:
        cheats.give_all_keys(world)
    if keys[pg.K_F11]:
        fullscreen = not fullscreen
        match(fullscreen):
            case True:
                scr = pg.display.set_mode((0,0),vsync=1,flags=pg.DOUBLEBUF|pg.FULLSCREEN)
            case False:
                scr = pg.display.set_mode(res.mult(3).tupld(),vsync=1,flags=pg.DOUBLEBUF)
    if keys[pg.K_F3]:
        infinite_render = not infinite_render
        match(infinite_render):
            case True:
                keeper = max_size
                max_size = 99999999
            case False:
                max_size = keeper
    if keys[pg.K_F1]:
        f1 = not f1
    if keys[pg.K_KP_PLUS]:
        player.shake_pow = 0
        world.finished = True
        created = False
        if world.level%3 == 0:
            pg.mixer.music.fadeout(500)
    if keys[pg.K_DELETE]:
        cheats.break_all_walls(world)

pg.mixer.pre_init(frequency=22500)
pg.mixer.music.load("mus/lvl_1.xm")
pg.mixer.music.play()

pathfind_count = 50

while running:
    time_1 = pg.time.get_ticks()
    clock.tick(fps_tick)
    mp1 = pg.mouse.get_pos()[0]
    world.entity_list = sorted(world.entity_list, key=lambda x: x.pos.dist_to(player.pos))
    raycast.cast_selection(player,world,2.0)
    repeat_key_press(pg.key.get_pressed())
    
    pathfind_count -= 1
    if pathfind_count == 0:
        if created:
            plpos = world.map_coords(player.pos)
            if randint(0,1) == 0 and ((world.path[plpos.y][plpos.x+1] == 0) and (world.path[plpos.y][plpos.x-1] == 0)) and ((world.path[plpos.y+1][plpos.x] != 0) and (world.path[plpos.y-1][plpos.x] != 0)):
                memory_block = world.get_block(player.pos.sub(Vec2(0,player.dir.y)))
                world.set_block(player.pos.sub(Vec2(0,player.dir.y)),Wall(world.theme))
                world.pathfind(player.pos)
                world.set_block(player.pos.sub(Vec2(0,player.dir.y)),memory_block)
            elif randint(0,1) == 0 and ((world.path[plpos.y+1][plpos.x] == 0) and (world.path[plpos.y-1][plpos.x] == 0)) and ((world.path[plpos.y][plpos.x+1] != 0) and (world.path[plpos.y][plpos.x-1] != 0)):
                world.set_block(player.pos.sub(Vec2(player.dir.x,0)),Wall(world.theme))
                world.pathfind(player.pos)
                world.set_block(player.pos.sub(Vec2(player.dir.x,0)),memory_block)
            else:
                world.pathfind(player.pos)
        pathfind_count = 50

    uii.hud.element_list[ind_dict['frames']].process(int(fps))
    if player.axes > 0:
        uii.hud.element_list[ind_dict["axes"]].prefix = "Axe: "
        uii.hud.element_list[ind_dict["axes"]].postfix = "%"
    else:
        uii.hud.element_list[ind_dict["axes"]].prefix = "AXE BR"
        uii.hud.element_list[ind_dict["axes"]].postfix = "KEN"
    uii.hud.element_list[ind_dict["axes"]].process(int(player.axes))
    uii.hud.element_list[ind_dict["coins"]].process(int(player.coins))
    uii.hud.element_list[ind_dict["level"]].process(int(world.level))
    if raycast.selected_entity != -1:
        uii.hud.element_list[ind_dict["description"]].process(world.entity_list[raycast.selected_entity].description)
        uii.hud.element_list[ind_dict["description"]].right_top(13.5)
    else:
        uii.hud.element_list[ind_dict["description"]].process("")
    
    textt = ("R " if world.key_state[0] else "") + ("G " if world.key_state[1] else "") + ("B " if world.key_state[2] else "")
    textt = "None" if textt == "" else textt
    uii.hud.element_list[ind_dict["keys"]].process(textt)

    player.inventory.send_data(uii.hud.element_list[ind_dict['inv']])

    for ev in pg.event.get():
        if ev.type == pg.QUIT:
            pg.quit()
            exit()
        if ev.type == pg.KEYDOWN:
            single_key_press(pg.key.get_pressed())
        if ev.type == pg.MOUSEBUTTONDOWN and pg.mouse.get_pressed()[0]:
            player.shake_pow = 10
            block = world.get_block(raycast.sel_block)
            if block != None:
                block.use(player,world,raycast.sel_block)
            if raycast.selected_entity != -1:
                world.entity_list[raycast.selected_entity].use(world,player)
                raycast.selected_entity -= 1
        if ev.type == pg.MOUSEBUTTONDOWN and pg.mouse.get_pressed()[2]:
            block = world.get_block(raycast.sel_block)
            if isinstance(block,Wall):
                if raycast.sel_normal.x == dir.north_v.x and raycast.sel_normal.y == dir.north_v.y:
                    block.north = texture[world.theme][5]
                elif raycast.sel_normal.x == dir.south_v.x and raycast.sel_normal.y == dir.south_v.y:
                    block.south = texture[world.theme][5]
                elif raycast.sel_normal.x == dir.east_v.x and raycast.sel_normal.y == dir.east_v.y:
                    block.east = texture[world.theme][5]
                elif raycast.sel_normal.x == dir.west_v.x and raycast.sel_normal.y == dir.west_v.y:
                    block.west = texture[world.theme][5]

    if created == False and randint(1,800) == 1:
        okay = False
        poss = world.random_free_pos()
        match world.theme:
            case 0:
                pass
            case 1:
                while okay == False:
                    poss = world.random_free_pos()
                    if poss.dist_to(player.pos) > world.size.dist()/4:
                        okay = True
                world.create_ent(NPC(poss,hitbox_size = 0.2,range = 10000))
                created = True
            case 2:
                pass
            case 3:
                while okay == False:
                    poss = world.random_free_pos()
                    if poss.dist_to(player.pos) > world.size.dist()/4:
                        okay = True
                world.create_ent(NPC(poss,hitbox_size = 0.2,range = 10000))
                created = True

    if world.finished == False and player.falling == False:
        delta_mouse = (mp1-pg.mouse.get_pos()[0])/135
        player.move(delta,pg.time.get_ticks()/(100),raycast.block_height,delta_mouse)

        for a in world.entity_list:
            if isinstance(a, NPC):
                a.ang = abs(((player.ang-math.atan2(-a.pos.y+player.pos.y,a.pos.x-player.pos.x)-(math.pi/2))%(2*math.pi))-(math.pi))
                a.move(delta,world)
                if a.check_coll(player.pos, player.hitbox_size):
                    pg.quit()
                    exit()
                if a.step_timer > 500:
                    world.entity_list.remove(a)
                    created = False
            if a.pos.dist_to(player.pos) > max_size:
                break
            elif isinstance(a,(Particle,Axe,KeyRed,KeyGreen,KeyBlue)):
                a.move(delta,pg.time.get_ticks()/(100),raycast.block_height)
            if isinstance(a, Pit):
                if a.check_coll(player.pos,player.hitbox_size) and player.height <= 7:
                    player.falling = True
            else:
                for a_c in world.entity_list:
                    if a_c.pos.dist_to(player.pos) > max_size:
                        break
                    if a_c != a and isinstance(a_c, NPC):
                        a.collide(a_c.pos,a_c.hitbox_size,delta,world,a_c.vel)
                a.collide(player.pos,player.hitbox_size,delta,world,player.vel)
            a.world_col(world, delta)
            if isinstance(a, Particle):
                a.check_for_living(world)
        player.world_col(world, delta)
    elif world.finished == True:
        transition += 1
        player.pos.x += math.cos(player.ang) * delta * 0.0004
        player.pos.y -= math.sin(player.ang) * delta * 0.0004
        player.vert_velocity -= 0.001 * delta
        player.height += player.vert_velocity * delta
        if player.height < 0 and not player.falling:
            player.height = 0
            player.vert_velocity = 0
    elif player.falling == True:
        transition += 1
        if transition > 0 and transition < 16:
            player.pos.x += math.cos(player.ang) * delta * 0.001
            player.pos.y -= math.sin(player.ang) * delta * 0.001
            player.vert_velocity -= 0.0004 * delta
            player.height += player.vert_velocity * delta
    match(transition):
        case 16:
            time.sleep(0.25)
            player.pos.x = 1.5
            player.camera_tilts = 0
            player.pos.y = 1.5
            player.vel.x = 0
            player.vel.y = 0
            player.ang = 0
            player.height = 0
            player.vert_velocity = 0
            world.key_state = [False,False,False]
            k_t = "None"
            created = False
            if world.finished:
                world.level += 1
                match(((world.level-1)/3)%4):
                    case 0:
                        pg.mixer.music.load("mus/lvl_1.xm")
                        pg.mixer.music.play()
                    case 1:
                        pg.mixer.music.load("mus/lvl_2.xm")
                        pg.mixer.music.play()
                    case 2:
                        pg.mixer.music.load("mus/lvl_3.xm")
                        pg.mixer.music.play()
                    case 3:
                        pg.mixer.music.load("mus/lvl_4.xm")
                        pg.mixer.music.play()
            elif player.falling:
                world.level -= 1
                world.level = max(world.level,1)
                match(((world.level)/3)%4):
                    case 1:
                        pg.mixer.music.load("mus/lvl_1.xm")
                        pg.mixer.music.play()
                    case 2:
                        pg.mixer.music.load("mus/lvl_2.xm")
                        pg.mixer.music.play()
                    case 3:
                        pg.mixer.music.load("mus/lvl_3.xm")
                        pg.mixer.music.play()
                    case 0:
                        pg.mixer.music.load("mus/lvl_4.xm")
                        pg.mixer.music.play()
            world.mapreg(Vec2(9+(4*(max(1,(world.level+2)//3))),9+(4*(max(1,(world.level+2)//3)))),world.level,player)
        case 30:
            world.finished = False
            player.falling = False
            transition = 0

    sas.blit(world.skybox,((player.ang/raycast.fov)*res.x%(res.x*2),0))
    sas.blit(world.skybox,((player.ang/raycast.fov)*res.x%(res.x*2)-(res.x*2),0))

    raycast.raycast(0,raycast.lines,player,world,max_size,f1)

    pause_bg.blit(sas,(0,0))
    pause_bg.fill((127,127,127),special_flags=pg.BLEND_RGB_MULT)

    if f1:
        uii.hud.render()

    tr_color = abs((-transition+15)*255/15)
    sas.fill((tr_color,tr_color,tr_color),special_flags=pg.BLEND_RGB_MULT)

    scr.blit(pg.transform.scale(sas,(pg.display.get_window_size())),(0,0))

    pg.display.flip()
    delta = pg.time.get_ticks() - time_1
    if delta != 0:
        fps = 1000.0 / delta
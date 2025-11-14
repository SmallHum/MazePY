from random import randint
import os
import numpy
from entity import *
from assets import *

class dir:
    north = 0
    west = 1
    south = 2
    east = 3
    north_v = Vec2(0,-1)
    west_v = Vec2(-1,0)
    south_v = Vec2(0,1)
    east_v = Vec2(1,0)

class Block:
    def __init__(self,north,west,south,east):
        self.north = north
        self.west = west
        self.south = south
        self.east = east
    def use(self,pl,wld,sel_block):
        pass

class Bounds(Block):
    def __init__(self,theme):
        super().__init__(texture[theme][2],texture[theme][2],texture[theme][2],texture[theme][2])
    def use(self,pl,wld,sel_block):
        snd_kick_stone.play()

class Wall(Block):
    def __init__(self,theme):
        super().__init__(texture[theme][0],texture[theme][0],texture[theme][0],texture[theme][0])
        self.particle = texture[theme][4]
    def use(self,pl,wld,sel_block):
        if pl.axes > 0:
            wld.set_block(sel_block,None)
            snd_break_block.play()
            pl.axes -= 1
            for i in range(7):
                wld.create_ent(Plank(sel_block.add(Vec2(0.5,0.5)),Vec2(randint(-10,10)*0.0001,randint(-10,10)*0.0001),wld.theme))
            wld.lightmap[sel_block.y][sel_block.x] = int((wld.lightmap[sel_block.y+1][sel_block.x]+wld.lightmap[sel_block.y-1][sel_block.x]+wld.lightmap[sel_block.y][sel_block.x+1]+wld.lightmap[sel_block.y][sel_block.x-1])/4)
        else:
            snd_kick_stone.play()

class Exit(Block):
    def __init__(self,theme):
        super().__init__(texture[theme][1],texture[theme][1],texture[theme][1],texture[theme][1])
    def use(self,pl,wld,sel_block):
        if wld.key_state == [True,True,True]:
            pl.shake_pow = 0
            wld.finished = True
            snd_door_open.play()
            if wld.level%3 == 0:
                pg.mixer.music.fadeout(500)
        else:
            snd_kick_stone.play()

class Map:
    def __init__(self,pathfile):
        self.entity_list = []
        self.path = pathfile
        if not pathfile is None:
            self.file = open(self.pathfile, "r+").readlines()[0].split(',')
            self.size = Vec2(int(self.file[0])+1,int(self.file[1])+1)
            self.map = numpy.empty(self.size.arrayd())
            for y in range(0,self.size.y):
                for x in range(0,self.size.x):
                    self.map[y][x] = int(self.file[2+x+(y*self.size.x)])
        else:
            self.size = Vec2(13,13)
            self.map = numpy.empty(self.size.arrayd())
        self.skybox = None
        self.theme = 0
        self.lightmap = numpy.empty(self.size.arrayd())
        self.key_state = [False,False,False]
        self.level = 1
        self.finished = True
        self.path = numpy.empty(self.size.arrayd())

    def set_key_state(self,col: int, state: bool):
        self.key_state[col] = state
    def get_block(self,pos: Vec2):
        return self.map[int(clamp(pos.y,0,self.size.y-1))][int(clamp(pos.x,0,self.size.x-1))]
    def set_block(self,pos: Vec2,block: Block):
        self.map[int(clamp(pos.y,0,self.size.y-1))][int(clamp(pos.x,0,self.size.x-1))] = block
    def get_light(self,pos: Vec2):
        return pow(int(self.lightmap[int(clamp(pos.y,0,self.size.y-1))][int(clamp(pos.x,0,self.size.x-1))])/7.0,1.5)
    def random_free_pos(self):
        return Vec2(randint(0,self.size.x//2-1)*2+1.5,randint(0,self.size.y//2-1)*2+1.5)
    def get_lerp_light(self,pos: Vec2):
        l1 = self.get_light(pos)
        l2 = self.get_light(pos.add(Vec2(0,1)))
        l3 = self.get_light(pos.add(Vec2(1,0)))
        l4 = self.get_light(pos.add(Vec2(1,1)))
        return lerf(lerf(l1,l2,pos.y%1),lerf(l3,l4,pos.y%1),pos.x%1)
    def get_texture(self,pos: Vec2):
        if self.get_block(pos) != None:
            if self.get_block(pos.add(Vec2(0,-0.0001))) == None:
                return self.get_block(pos).north
            elif self.get_block(pos.add(Vec2(0,0.0001))) == None:
                return self.get_block(pos).south
            elif self.get_block(pos.add(Vec2(-0.0001,0))) == None:
                return self.get_block(pos).west
            elif self.get_block(pos.add(Vec2(0.0001,0))) == None:
                return self.get_block(pos).east
        return None
    def get_normal(self,pos: Vec2,precise):
        if self.get_block(pos.add(Vec2(0,-precise))) == None:
            return Vec2(0,-1)
        elif self.get_block(pos.add(Vec2(0,precise))) == None:
            return Vec2(0,1)
        elif self.get_block(pos.add(Vec2(-precise,0))) == None:
            return Vec2(-1,0)
        elif self.get_block(pos.add(Vec2(precise,0))) == None:
            return Vec2(1,0)
        else:
            return Vec2(0,0)
    def get_id(self,pos: Vec2):
        return self.map[int(clamp(pos.y,0,self.size.y-1))][int(clamp(pos.x,0,self.size.x-1))]
    def map_coords(self,pos: Vec2):
        return Vec2(int(clamp(pos.x,0,self.size.x-1)),int(clamp(pos.y,0,self.size.y-1)))
    def create_ent(self,ent):
        self.entity_list += [ent]
    def mapreg(self,new_size: Vec2, level, player: Player):
        self.size.x = new_size.x
        self.size.y = new_size.y
        self.map = [[0 for i in range(self.size.x)] for j in range(self.size.y)]
        self.path = numpy.empty(self.size.arrayd())
        self.lightmap = numpy.empty(self.size.arrayd())
        self.free_arr = numpy.empty([int((self.size.x-1)/2),int((self.size.y-1)/2)])
        self.entity_list = []
        self.theme = (math.floor((level-1)/3))%4
        self.skybox = texture[self.theme][3]
        for j in range(0,self.size.y):
            for i in range(0,self.size.x):
                self.lightmap[j][i] = 0
                self.map[j][i] = None
                if j%2==0 and i%2==0:
                    self.map[j][i] = Wall(self.theme)
                if j%2==1 and i%2==0 and randint(-1,1) == 0:
                    self.map[j][i] = Wall(self.theme)
                if j%2==0 and i%2==1 and randint(-1,1) == 0:
                    self.map[j][i] = Wall(self.theme)
                self.map[0][i] = Bounds(self.theme)
                self.map[self.size.y-1][i] = Bounds(self.theme)
                self.map[j][0] = Bounds(self.theme)
                self.map[j][self.size.x-1] = Bounds(self.theme)
                self.map[2][1] = None
                self.map[1][2] = None
        exit_pos = [randint(3,(self.size.y-3)/2)*2,randint(3,(self.size.x-3)/2)*2-1]
        self.map[exit_pos[0]][exit_pos[1]] = Exit(self.theme)

        if self.map[exit_pos[0]-1][exit_pos[1]] != None:
            self.map[exit_pos[0]][exit_pos[1]].north = texture[self.theme][0]
        if self.map[exit_pos[0]+1][exit_pos[1]] != None:
            self.map[exit_pos[0]][exit_pos[1]].south = texture[self.theme][0]
        if self.map[exit_pos[0]][exit_pos[1]-1] != None:
            self.map[exit_pos[0]][exit_pos[1]].west = texture[self.theme][0]
        if self.map[exit_pos[0]][exit_pos[1]+1] != None:
            self.map[exit_pos[0]][exit_pos[1]].east = texture[self.theme][0]

        self.lightmap[exit_pos[0]][exit_pos[1]] = 7
        
        r_pose = Vec2(randint(3,(self.size.x-3)/2)*2-0.5,randint(3,(self.size.y-3)/2)*2-0.5)
        while (r_pose.x == 1.5 and r_pose.y == 1.5):
            r_pose = Vec2(randint(3,(self.size.x-3)/2)*2-0.5,randint(3,(self.size.y-3)/2)*2-0.5)
        self.create_ent(KeyRed(r_pose))

        g_pose = Vec2(randint(3,(self.size.x-3)/2)*2-0.5,randint(3,(self.size.y-3)/2)*2-0.5)
        while (g_pose.x == r_pose.x and g_pose.y == r_pose.y) or (g_pose.x == 1.5 and g_pose.y == 1.5) or g_pose.dist_to(r_pose) < new_size.x*0.2:
            g_pose = Vec2(randint(3,(self.size.x-3)/2)*2-0.5,randint(3,(self.size.y-3)/2)*2-0.5)
        self.create_ent(KeyGreen(g_pose))

        b_pose = Vec2(randint(3,(self.size.x-3)/2)*2-0.5,randint(3,(self.size.y-3)/2)*2-0.5)
        while (b_pose.x == r_pose.x and b_pose.y == r_pose.y) or (b_pose.x == g_pose.x and b_pose.y == g_pose.y) or (b_pose.x == 1.5 and b_pose.y == 1.5) or (b_pose.dist_to(r_pose) < new_size.x*0.2 or b_pose.dist_to(g_pose) < new_size.x*0.2):
            b_pose = Vec2(randint(3,(self.size.x-3)/2)*2-0.5,randint(3,(self.size.y-3)/2)*2-0.5)
        self.create_ent(KeyBlue(b_pose))

        def entity_here(coord):
            not_here = True
            for a in self.entity_list:
                if self.map_coords(a.pos).x == self.map_coords(coord).x and self.map_coords(a.pos).y == self.map_coords(coord).y:
                    not_here = False
                    break
            return not_here
        for y in range(int((self.size.y-3)/2)):
            for x in range(int((self.size.x-3)/2)):
                if self.map[y*2+3][x*2+2] == None and self.map[y*2+1][x*2+2] == None and self.map[y*2+2][x*2+3] == None and self.map[y*2+2][x*2+1] == None:
                    self.map[y*2+2][x*2+2] = None
        for y in range(int((self.size.y-1)/2)):
            for x in range(int((self.size.x-1)/2)):
                if randint(0,8) == 0:
                    self.lightmap[y*2+2][x*2+1] = 7
                free_cells = 0
                if self.map[y*2+2][x*2+1] == None:
                    free_cells += 1
                if self.map[y*2][x*2+1] == None:
                    free_cells += 1
                if self.map[y*2+1][x*2+2] == None:
                    free_cells += 1
                if self.map[y*2+1][x*2] == None:
                    free_cells += 1
                if self.map[y*2+2][x*2+2] == None:
                    free_cells -= 1
                if self.map[y*2][x*2+2] == None:
                    free_cells -= 1
                if self.map[y*2][x*2] == None:
                    free_cells -= 1
                if self.map[y*2+2][x*2] == None:
                    free_cells -= 1
                if (isinstance(self.map[y*2+2][x*2+1],Wall) or isinstance(self.map[y*2][x*2+1],Wall) or isinstance(self.map[y*2+1][x*2+2],Wall) or isinstance(self.map[y*2+1][x*2],Wall)):
                    free_cells = 0
                self.free_arr[y][x] = free_cells
                furniture_type = randint(0,10)
                if randint(0,300) == 0 and (not (y == 0 and x == 0)) and entity_here(Vec2((x*2)+1.5,(y*2)+1.5)):
                    self.create_ent(Axe(Vec2((x*2)+1.5,(y*2)+1.5)))
                if free_cells == 1 and entity_here(Vec2((x*2)+1.5,(y*2)+1.5)) and (not (y == 0 and x == 0)):
                    match(furniture_type):
                        case 0:
                            self.create_ent(Chest(Vec2((x*2)+1.5,(y*2)+1.5)))
                        case 1:
                            self.create_ent(Statue(Vec2((x*2)+1.5,(y*2)+1.5)))
                        case 2:
                            self.create_ent(Anvil(Vec2((x*2)+1.5,(y*2)+1.5),int(randint(3,6)*math.log2(2*self.level)),int(0.5*randint(3,6)*math.log(10*self.level,7))))
                        case 3:
                            self.create_ent(Anvil(Vec2((x*2)+1.5,(y*2)+1.5),int(randint(3,6)*math.log2(2*self.level)),int(0.5*randint(3,6)*math.log(10*self.level,7))))
                        case 4:
                            self.create_ent(Chest(Vec2((x*2)+1.5,(y*2)+1.5)))
                if self.level > 2 and randint(0,15) == 0 and (not (y == 0 and x == 0)) and entity_here(Vec2((x*2)+1.5,(y*2)+1.5)):
                    self.create_ent(Pit(Vec2((x*2)+1.5,(y*2)+1.5)))
        for iter in range(0,7):
            for y in range(0,self.size.y):
                for x in range(0,self.size.x):
                    if y-1 > 0 and self.lightmap[y][x] == 7-iter and self.lightmap[y-1][x] < 7-iter and self.map[y-1][x] == None:
                        self.lightmap[y-1][x] = 6-iter
                    if y+1 < self.size.y and self.lightmap[y][x] == 7-iter and self.lightmap[y+1][x] < 7-iter and self.map[y+1][x] == None:
                        self.lightmap[y+1][x] = 6-iter
                    if x+1 < self.size.x and self.lightmap[y][x] == 7-iter and self.lightmap[y][x+1] < 7-iter and self.map[y][x+1] == None:
                        self.lightmap[y][x+1] = 6-iter
                    if x-1 > 0 and self.lightmap[y][x] == 7-iter and self.lightmap[y][x-1] < 7-iter and self.map[y][x-1] == None:
                        self.lightmap[y][x-1] = 6-iter
        for y in range(0,self.size.y):
            for x in range(0,self.size.x):
                match(self.theme):
                    case 0:
                        self.lightmap[y][x] += 7
                    case 1:
                        self.lightmap[y][x] += 1
                    case 2:
                        self.lightmap[y][x] += 1
                    case 3:
                        self.lightmap[y][x] += 3
                self.lightmap[y][x] = min(self.lightmap[y][x],7)
        self.pathfind(player.pos)

    def pathfind(self, target: Vec2):
        tar_map = self.map_coords(target)
        self.path = numpy.zeros(self.size.arrayd())
        rad = self.size.x + self.size.y
        self.path[tar_map.y][tar_map.x] = rad
        for t in range(rad):
            for y in range(clamp(tar_map.y-t,0,self.size.y),clamp(tar_map.y+t,0,self.size.y)):
                for x in range(clamp(tar_map.x-t,0,self.size.x),clamp(tar_map.x+t,0,self.size.x)):
                    if self.path[y][x] > 0:
                        if self.path[y][min(x+1,self.size.x-1)] == 0 and (self.map[y][min(x+1,self.size.x-1)] == None):
                            self.path[y][min(x+1,self.size.x-1)] = self.path[y][x]-1
                        if self.path[y][max(x-1,0)] == 0 and (self.map[y][max(x-1,0)] == None):
                            self.path[y][max(x-1,0)] = self.path[y][x]-1
                        if self.path[max(y-1,0)][x] == 0 and (self.map[max(y-1,0)][x] == None):
                            self.path[max(y-1,0)][x] = self.path[y][x]-1
                        if self.path[min(y+1,self.size.y-1)][x] == 0 and (self.map[min(y+1,self.size.y-1)][x] == None):
                            self.path[min(y+1,self.size.y-1)][x] = self.path[y][x]-1
from inventory import *

class Entity:
    def __init__(self,pos: Vec2,vel: Vec2, ang):
        self.pos = pos
        self.vel = vel
        self.ang = ang # radians
        self.accel = 1
    def move(self,delta,time,block_height):
        self.pos.add(mult(self.vel,delta))

class StaticSprite(Entity):
    def __init__(self,pos: Vec2, sprite: pg.Surface, hitbox_size: float|int|None = 0.2, height = 0):
        self.height = height
        self.dist_to_cam = 1
        self.sprite = sprite
        if not sprite is None:
            self.sprite = pg.transform.scale(self.sprite,(self.sprite.get_size()[0]*3,self.sprite.get_size()[1]*3))
        self.hitbox_size = hitbox_size
        self.sound = None
        super().__init__(pos,Vec2(0,0),0)
    def change_sprite(self,im):
        self.sprite = im
        self.sprite = pg.transform.scale(self.sprite,(self.sprite.get_size()[0]*3,self.sprite.get_size()[1]*3))
    def check_coll(self,pos: Vec2, hitbox_size):
        if pos.dist_to(self.pos) < self.hitbox_size + hitbox_size and (not self.hitbox_size is None):
            return True
        return False
    def collide(self,pos: Vec2, hitbox_size, delta, world, vel = Vec2(0,0)):
        if pos.dist_to(self.pos) < self.hitbox_size + hitbox_size and (not self.hitbox_size is None):
            pos.x += pos.add(self.pos.mult(-1)).norm().x*vel.dist()*delta
            pos.y += pos.add(self.pos.mult(-1)).norm().y*vel.dist()*delta
    def use(self,lvl,pl):
        pass
    def world_col(self,lvl,delta):
        pass

class Chest(StaticSprite):
    def __init__(self,pos: Vec2):
        super().__init__(pos,chest,0.1,30)
        self.sound = pg.mixer.Sound("sfx/chest_open.ogg")
        self.opened = False
        self.coin_ammount = randint(4,10)
        self.description = "Chest full of coins."
    def open(self):
        self.change_sprite(chest_opened)
    def use(self,lvl,pl):
        if self.opened == False:
            pl.coins += self.coin_ammount
            self.open()
            for i in range(self.coin_ammount):
                lvl.create_ent(Coin(Vec2(self.pos.x,self.pos.y),Vec2(randint(-10,10)*0.0001,randint(-10,10)*0.0001).add(Vec2((self.pos.x-pl.pos.x)*-0.0003,(self.pos.y-pl.pos.y)*-0.0003))))
            self.sound.play()
            self.opened = True
            self.description = "Now it's empty."
        else:
            snd_kick_stone.play()

class Anvil(StaticSprite):
    def __init__(self,pos: Vec2,cost,gives):
        super().__init__(pos,anvil,0.1,20)
        self.cost = cost
        self.gives = gives
        self.description = str(gives) + "% fix for " + str(cost) + " coins!"
        self.sound = pg.mixer.Sound("sfx/anvil.ogg")
    def use(self,lvl,pl):
        if pl.axes > 0 and pl.coins >= self.cost:
            pl.coins -= self.cost
            pl.axes += self.gives
            pl.axes = min(pl.axes,100)
            self.sound.play()
            for i in range(8):
                lvl.create_ent(MetalScrap(Vec2(self.pos.x,self.pos.y),Vec2(randint(-10,10)*0.0001,randint(-10,10)*0.0001).add(Vec2((self.pos.x-pl.pos.x)*-0.0003,(self.pos.y-pl.pos.y)*-0.0003))))
            lvl.entity_list.remove(self)
        else:
            snd_kick_stone.play()

class Pit(StaticSprite):
    def __init__(self,pos: Vec2):
        super().__init__(pos,spr_pit,0.5,60)
        self.description = ""

class KeyRed(StaticSprite):
    def __init__(self,pos: Vec2):
        super().__init__(pos,key_r,0.1,0)
        self.sound = pg.mixer.Sound("sfx/key_pickup.ogg")
        self.description = "A red key."
    def move(self,delta,time,block_height):
        self.height = math.sin(time*0.5)*10
    def collide(self, pos: Vec2, hitbox_size, delta, world, vel=Vec2(0, 0)):
        pass
    def use(self,lvl,pl):
        lvl.entity_list.remove(self)
        lvl.set_key_state(0,True)
        self.sound.play()

class KeyGreen(StaticSprite):
    def __init__(self,pos: Vec2):
        super().__init__(pos,key_g,0.1,0)
        self.sound = pg.mixer.Sound("sfx/key_pickup.ogg")
        self.description = "A green key."
    def move(self,delta,time,block_height):
        self.height = math.sin(time*0.5)*10
    def collide(self, pos: Vec2, hitbox_size, delta, world, vel=Vec2(0, 0)):
        pass
    def use(self,lvl,pl):
        lvl.entity_list.remove(self)
        lvl.set_key_state(1,True)
        self.sound.play()

class KeyBlue(StaticSprite):
    def __init__(self,pos: Vec2):
        super().__init__(pos,key_b,0.1,0)
        self.sound = pg.mixer.Sound("sfx/key_pickup.ogg")
        self.description = "A blue key."
    def move(self,delta,time,block_height):
        self.height = math.sin(time*0.5)*10
    def collide(self, pos: Vec2, hitbox_size, delta, world, vel=Vec2(0, 0)):
        pass
    def use(self,lvl,pl):
        lvl.entity_list.remove(self)
        lvl.set_key_state(2,True)
        self.sound.play()

class Axe(StaticSprite):
    def __init__(self,pos: Vec2):
        super().__init__(pos,tex_axe,0.1,0)
        self.sound = pg.mixer.Sound("sfx/axe_pick.ogg")
        self.description = "Axes. They're very rare."
    def move(self,delta,time,block_height):
        self.height = math.sin(time*0.5)*10
    def collide(self, pos: Vec2, hitbox_size, delta, world, vel=Vec2(0, 0)):
        pass
    def use(self,lvl,pl):
        lvl.entity_list.remove(self)
        pl.axes += 5
        pl.axes = min(pl.axes,100)
        self.sound.play()

class Statue(StaticSprite):
    def __init__(self,pos: Vec2):
        super().__init__(pos,statue,0.1,-8)
        self.sound = pg.mixer.Sound("sfx/rock_kick.ogg")
        self.description = "They know."
    def use(self,lvl,pl):
        self.sound.play()

class Particle(StaticSprite):
    def __init__(self,pos: Vec2, sprite: pg.Surface, size, hei, boyancy, friction,vert_vel, lifespan, hits_floor: bool, gravity, sound):
        super().__init__(pos,sprite,size,hei)
        self.description = ""
        self.boyancy = boyancy
        self.friction = friction
        self.vert_vel = vert_vel
        self.lifespan = lifespan
        self.living = 0
        self.sound = sound

        self.hits_floor = hits_floor
        self.gravity = gravity
    def move(self,delta,time,block_height):
        self.living += delta
        self.pos.x += self.vel.x * delta
        self.pos.y += self.vel.y * delta
        self.height -= self.vert_vel * delta * 0.003
        self.vert_vel += self.gravity * delta
        self.lifespan += randint(-100,100)
    def check_for_living(self,lvl):
        if self.living > self.lifespan:
            lvl.entity_list.remove(self)
    def collide(self, pos: Vec2, hitbox_size, delta, world, vel=Vec2(0, 0)):
        pass
    def world_col(self, world, delta):
        vert_coll = False
        horiz_coll = False
        if world.get_block(self.pos.add(Vec2(0.2*sign(self.vel.x),0))) != None:
            self.pos.x -= self.vel.x*delta
            horiz_coll = True
        if world.get_block(self.pos.add(Vec2(0,0.2*sign(self.vel.y)))) != None:
            self.pos.y -= self.vel.y*delta
            vert_coll = True
        if (vert_coll == False and horiz_coll == False) and world.get_block(self.pos.add(Vec2(0.2*sign(self.vel.x),0.2*sign(self.vel.y)))) != None:
            self.pos.x -= sign(self.vel.x)*self.vel.dist()*delta/math.sqrt(2)
            self.pos.y -= sign(self.vel.y)*self.vel.dist()*delta/math.sqrt(2)
            if self.sound != None:
                self.sound.play()
        if self.height > 80:
            self.height = 80
            self.vert_vel *= -self.boyancy
            if self.sound != None:
                self.sound.play()
            self.vel.x = self.vel.x * self.friction
            self.vel.y = self.vel.y * self.friction

class Coin(Particle):
    def __init__(self, pos: Vec2, vel: Vec2):
        super().__init__(pos, spr_coin, 0.05, 0, 0.8, 0.9, randint(100,200), 1000, True, -0.98, pg.mixer.Sound("sfx/key_pickup.ogg"))
        self.vel = vel
        self.sound.set_volume(0.3)

class Plank(Particle):
    def __init__(self, pos: Vec2, vel: Vec2,theme):
        super().__init__(pos, texture[theme][4], 0.05, 0, 0.3, 0.9, randint(100,200), 250, True, -0.98, pg.mixer.Sound("sfx/plank_fall.ogg"))
        self.vel = vel
        self.pos.x += randint(-6,6)*0.05
        self.pos.y += randint(-6,6)*0.05
        self.height += randint(-30,30)

class MetalScrap(Particle):
    def __init__(self, pos: Vec2, vel: Vec2):
        super().__init__(pos, spr_metal_scrap, 0.05, 0, 0.3, 0.9, randint(100,200), 250, True, -0.98, pg.mixer.Sound("sfx/anvil.ogg"))
        self.vel = vel
        self.pos.x += randint(-6,6)*0.02
        self.pos.y += randint(-6,6)*0.02
        self.height += randint(-30,30)

class Player(Entity):
    def __init__(self, pos: Vec2 = Vec2(0,0), ang = 0):
        self.dir = Vec2(0,0)
        self.shake_pow = 0
        self.shake = Vec2(0,0)
        self.axes = 3
        self.hitbox_size = 0.2
        super().__init__(pos,Vec2(0,0),ang)
        self.accel = 0.2
        self.speed = 0.006
        self.height = 0
        self.camera_tilts = 0
        self.vert_velocity = 0
        self.falling = False
        self.coins = 0
        self.sensivity = 1
        self.inventory = Inventory(4,0)
    def move(self,delta,time,block_height,mouse_mov):
        self.ang += mouse_mov * self.sensivity
        if pg.mouse.get_pos()[0] < 10+abs(mouse_mov)*200 or pg.mouse.get_pos()[0] > res.x-abs(mouse_mov)*135:
            pg.mouse.set_pos(res.mult(0.5).tupld())
        keys = pg.key.get_pressed()
        if keys[pg.K_w]:
            self.dir.x = 1
        elif keys[pg.K_s]:
            self.dir.x = -1
        else:
            self.dir.x = 0
        if keys[pg.K_a]:
            self.dir.y = 1
        elif keys[pg.K_d]:
            self.dir.y = -1
        else:
            self.dir.y = 0
        if keys[pg.K_SPACE] and self.height == 0 and not self.falling:
            self.vert_velocity += 0.35
            self.vel.x *= 1.1
            self.vel.y *= 1.1
        self.shake_pow -= int(self.shake_pow > 0)
        self.shake.x = math.sin(self.shake_pow*0.25) * self.shake_pow * 0.005
        self.shake.y = math.cos(time*0.5-1.45) * self.shake_pow * 0.005
        self.vel = lerp(self.vel,mult(self.dir.rotate(self.ang).norm(),self.speed),self.accel)
        self.pos.x += self.vel.x * delta
        self.pos.y += self.vel.y * delta
        self.camera_tilts = (self.vel.dist()*math.sin(time)*block_height*32 + self.shake_pow)
        self.vert_velocity -= 0.001 * delta
        self.height += self.vert_velocity * delta
        if self.height < 0 and not self.falling:
            self.height = 0
            self.vert_velocity = 0
    def world_col(self, world, delta):
        vert_coll = False
        horiz_coll = False
        if world.get_block(self.pos.add(Vec2(0.2*sign(self.vel.x),0))) != None:
            self.pos.x -= self.vel.x*delta
            horiz_coll = True
        if world.get_block(self.pos.add(Vec2(0,0.2*sign(self.vel.y)))) != None:
            self.pos.y -= self.vel.y*delta
            vert_coll = True
        if (vert_coll == False and horiz_coll == False) and world.get_block(self.pos.add(Vec2(0.2*sign(self.vel.x),0.2*sign(self.vel.y)))) != None:
            self.pos.x -= sign(self.vel.x)*self.vel.dist()*delta/math.sqrt(2)
            self.pos.y -= sign(self.vel.y)*self.vel.dist()*delta/math.sqrt(2)

class NPC(StaticSprite):
    def __init__(self, pos: Vec2 = Vec2(0,0), sprite: pg.Surface = def_npc, ang = 0, range: int = 999999999, hitbox_size = 0.2):
        self.range = range
        self.dir = Vec2(0,0)
        self.ang = ang
        self.step_sound = snd_step
        self.step_timer = 0
        self.ambient_sound = snd_scream
        self.description = ""
        super().__init__(pos,sprite,hitbox_size)
        self.accel = 0.025
        self.speed = 0.006
        self.height = 0
    def world_col(self, world, delta):
        vert_coll = False
        horiz_coll = False
        if world.get_block(self.pos.add(Vec2(0.2*sign(self.vel.x),0))) != None:
            self.pos.x -= self.vel.x*delta
            horiz_coll = True
        if world.get_block(self.pos.add(Vec2(0,0.2*sign(self.vel.y)))) != None:
            self.pos.y -= self.vel.y*delta
            vert_coll = True
        if (vert_coll == False and horiz_coll == False) and world.get_block(self.pos.add(Vec2(0.2*sign(self.vel.x),0.2*sign(self.vel.y)))) != None:
            self.pos.x -= sign(self.vel.x)*self.vel.dist()*delta/math.sqrt(2)
            self.pos.y -= sign(self.vel.y)*self.vel.dist()*delta/math.sqrt(2)
    def move(self,delta,lvl):
        pos_map = self.pos.intg()
        rad = lvl.size.x + lvl.size.y
        close = lvl.path[pos_map.y][pos_map.x]
        range_on_map = rad - close
        if range_on_map <= self.range:
            if lvl.path[pos_map.y][min(pos_map.x+1,lvl.size.x-1)] > lvl.path[pos_map.y][pos_map.x]:
                self.dir.x = self.speed
            elif lvl.path[pos_map.y][max(pos_map.x-1,0)] > lvl.path[pos_map.y][pos_map.x]:
                self.dir.x = -self.speed
            elif lvl.path[pos_map.y][pos_map.x] > lvl.path[pos_map.y][max(pos_map.x-1,0)] and lvl.path[pos_map.y][pos_map.x] > lvl.path[pos_map.y][min(pos_map.x+1,lvl.size.x-1)]:
                self.dir.x = -sign(self.pos.x%1-0.5)*self.speed
            else:
                self.dir.x = self.speed * randrange(-1,1)
            if lvl.path[min(pos_map.y+1,lvl.size.y-1)][pos_map.x] > lvl.path[pos_map.y][pos_map.x]:
                self.dir.y = self.speed
            elif lvl.path[max(pos_map.y-1,0)][pos_map.x] > lvl.path[pos_map.y][pos_map.x]:
                self.dir.y = -self.speed
            elif lvl.path[pos_map.y][pos_map.x] > lvl.path[max(pos_map.y-1,0)][pos_map.x] and lvl.path[pos_map.y][pos_map.x] > lvl.path[min(pos_map.y+1,lvl.size.y-1)][pos_map.x]:
                self.dir.y = -sign(self.pos.y%1-0.5)*self.speed
            else:
                self.dir.y = self.speed * randrange(-1,1)
            self.step_timer += 1
        else:
            self.dir = Vec2(0,0)
        self.vel = lerp(self.vel,self.dir,self.accel)
        self.pos.x += self.vel.x * delta
        self.pos.y += self.vel.y * delta
        if self.step_timer%(15) == 0:
            x = clamp(abs(self.ang),0,math.pi)/math.pi
            leftt = min(1.0,2*x)
            rightt = min(1.0,2-(2*x))
            steps_channel.set_volume(leftt*close/rad,rightt*close/rad)
            steps_channel.play(self.step_sound)
            steps_channel.set_volume(leftt,rightt)
        elif close == lvl.size.x + lvl.size.y:
            self.ambient_sound.play()
from map import *

pg.font.init()

font_size = 16
mini = 10
font = pg.font.SysFont('Courier New', font_size)
mini_font = pg.font.SysFont('Courier New', mini)
main_color = pg.Color(125,125,125)
focused_color = pg.Color(63,63,63)
pressed_color = pg.Color(255,255,255)

class UiElement:
    def __init__(self,pos: Vec2,surf: pg.Surface):
        self.pos = pos
        self.surf = surf
    def process(self):
        pass

class Text(UiElement):
    def __init__(self,text,pos: Vec2):
        self.text = text
        self.font_size = font_size
        self.font = font
        super().__init__(pos,self.font.render(self.text, False, WHITE))
    def process(self, text):
        self.text = text
        self.surf = self.font.render(self.text, False, WHITE)
    def left_top(self,line):
        self.pos.x = self.font_size
        self.pos.y = 1.5*self.font_size*(0.64+line)
    def right_top(self,line):
        self.pos.x = res.x - 32 - (0.6*len(self.text)*self.font_size)
        self.pos.y = 1.5*self.font_size*(0.6666+line)
    def center(self):
        self.pos.x = (res.x - (len(self.text)*self.font_size*0.6666)) * 0.5
        self.pos.y = (res.y - (1.5*self.font_size)) * 0.5

class Indicator(Text):
    def __init__(self,prefix = "Value: ",postfix = " units", pos: Vec2 = Vec2(0,0)):
        self.value = 0
        self.prefix = prefix
        self.postfix = postfix
        super().__init__(self.prefix + str(self.value) + self.postfix, pos)
    def process(self,value):
        self.value = value
        self.text = self.prefix + str(self.value) + self.postfix
        super().process(self.text)

class Button(Text):
    def __init__(self,text,pos: Vec2 = Vec2(0,0)):
        self.pressed = False
        self.focused = False
        super().__init__(text,pos)
        self.bg_rect = pg.Rect(0,0,(len(text)*0.6666*self.font_size),(self.font_size))
        self.press_displ = 2
        self.color = main_color
        self.cooldown = 0
        self.surf = pg.Surface(self.bg_rect.size)
        self.surf.fill(main_color,self.bg_rect)
        self.surf.blit(self.font.render(self.text, False, WHITE),(2,-2))
    def process(self):
        if self.pressed:
            self.cooldown -= 1
        if self.cooldown == 1:
            self.cooldown = 0
            self.pressed = False
            self.pos.y -= self.press_displ
            self.color = main_color
        self.surf.fill(BLACK)
        self.surf.fill(self.color,self.bg_rect)
        self.surf.blit(font.render(self.text, False, WHITE),(2,-2))
    def focus(self):
        self.focused = True
        self.color = focused_color
    def unfocus(self):
        self.focused = False
        self.color = main_color
    def press(self):
        self.pressed = True
        self.cooldown = 2
        self.color = pressed_color
        self.pos.y += self.press_displ
    def collided(self,point):
        return self.bg_rect.move(self.pos.x,self.pos.y).collidepoint(point[0]*0.3333,point[1]*0.3333)

class Polzunok(UiElement):
    def __init__(self,pos: Vec2, width):
        self.polz_pos = 0 #from 0 to 1
        self.color = main_color
        self.width = width
        self.polz_rect = pg.Rect(0,3,self.width,2)
        self.pressed = False
        super().__init__(pos,pg.Surface((self.width,8)))
    def process(self):
        match(self.pressed):
            case True:
                self.color = pressed_color
            case False:
                self.color = main_color
        self.polz_pos = max(min(self.polz_pos,1),0)
        self.surf.fill((0,0,0))
        self.surf.fill(self.color,self.polz_rect)
        self.surf.fill(BLACK,pg.Rect(((self.width-8)*self.polz_pos),0,8,8))
        self.surf.fill(self.color,pg.Rect(((self.width-8)*self.polz_pos)+1,1,6,6))
    def collided(self,point):
        return self.polz_rect.move(self.pos.x,self.pos.y).collidepoint(point[0]*0.3333,point[1]*0.3333)

class Slot(UiElement):
    def __init__(self,item: Item):
        self.item = item
        self.selected = False
        super().__init__(Vec2(0,0),pg.Surface((20,20)))
    def process(self):
        self.surf.fill((95,95,95))
        if self.item != None:
            self.surf.blit(pg.transform.scale(self.item.icon,(16,16)),(2,2))
        if self.selected:
            pg.draw.lines(self.surf,(255,255,255),True,[(0,0),(0,19),(19,19),(19,0)])

class VertContainer(UiElement):
    def __init__(self,spacing):
        self.element_list = []
        self.spacing = spacing
    def add_el(self, el: UiElement):
        if len(self.element_list) != 0:
            pos_disp = 0
            pos_disp = self.element_list[len(self.element_list)-1].pos.y + (self.spacing) + self.element_list[len(self.element_list)-1].surf.get_height()
            self.element_list += [el]
            el.pos.x = self.pos.x
            el.pos.y = pos_disp
        else:
            self.element_list += [el]
            el.pos.x = self.pos.x
            el.pos.y = self.pos.y

class HorizContainer(UiElement):
    def __init__(self,spacing):
        self.element_list = []
        self.spacing = spacing
    def add_el(self, el: UiElement):
        if len(self.element_list) != 0:
            pos_disp = 0
            pos_disp = self.element_list[len(self.element_list)-1].pos.x + (self.spacing * len(self.element_list)) + len(self.element_list).surf.get_width()
            self.element_list += [el]
            el.pos.x = self.pos.x + pos_disp
        else:
            self.element_list += [el]
            el.pos.x = self.pos.x
            el.pos.y = self.pos.y
        
class UI:
    def __init__(self):
        self.surf = pg.Surface(res.tupld())
        self.surf: pg.Surface
        self.element_list = []
    def add_el(self, el: UiElement):
        self.element_list += [el]
    def add_container(self, cont: VertContainer|HorizContainer):
        for el in cont.element_list:
            self.element_list += [el]
    def render(self):
        self.surf.fill(BLACK)
        self.surf.set_colorkey(BLACK)
        for el in self.element_list:
            if isinstance(el, VertContainer):
                for subel in el.element_list:
                    self.surf.blit(subel.surf,subel.pos.tupld())
                continue
            self.surf.blit(el.surf,el.pos.tupld())
        sas.blit(self.surf,(0,0))

class u:
    def __init__(self):
        self.hud = UI()

        self.fps_ind = Indicator(""," FPS",Vec2(0,0))
        self.fps_ind.right_top(0)
        self.hud.add_el(self.fps_ind)

        self.level_ind = Indicator("Level ","",Vec2(0,0))
        self.level_ind.left_top(0)
        self.hud.add_el(self.level_ind)

        self.axes_ind = Indicator("Axe: ","%",Vec2(0,0))
        self.axes_ind.left_top(1)
        self.hud.add_el(self.axes_ind)

        self.coins_ind = Indicator(""," coins",Vec2(0,0))
        self.coins_ind.left_top(2)
        self.hud.add_el(self.coins_ind)

        self.keys_ind = Indicator("Keys: ","",Vec2(0,0))
        self.keys_ind.left_top(8)
        self.hud.add_el(self.keys_ind)

        self.description = Text("dfsdf",Vec2(0,0))
        self.description.right_top(13)
        self.description.font = mini_font
        self.description.font_size = mini
        self.hud.add_el(self.description)

        self.inventory = VertContainer(2)
        self.inventory.pos = Vec2(287,64)
        self.hud.add_el(self.inventory)

        self.options = UI()

        self.back_butt = Button("Back to game",Vec2(0,0))
        self.back_butt.center()
        self.back_butt.pos.y += 64
        self.options.add_el(self.back_butt)

        self.quit_butt = Button("Quit",Vec2(0,0))
        self.quit_butt.center()
        self.quit_butt.pos.y += 96
        self.options.add_el(self.quit_butt)

        self.menu_text = Text("Options",Vec2(0,0))
        self.menu_text.center()
        self.menu_text.pos.y -= 96
        self.options.add_el(self.menu_text)

        self.sensivity_polz = Polzunok(Vec2(128,128),64)
        self.sensivity_polz.pos.x -= 64
        self.sensivity_polz.polz_pos = 0.4
        self.options.add_el(self.sensivity_polz)

        self.sens_text = Indicator("Sensivity: ","",Vec2(116,108))
        self.sens_text.pos.x -= 64
        self.sens_text.font_size = 12
        self.sens_text.font = pg.font.SysFont('Courier New', 12)
        self.sens_text.process(1.0)
        self.options.add_el(self.sens_text)

        self.res_polz = Polzunok(Vec2(128,128),64)
        self.res_polz.pos.x += 64
        self.res_polz.polz_pos = 0.8
        self.options.add_el(self.res_polz)

        self.res_text = Indicator("Resolution: ","",Vec2(116,108))
        self.res_text.font_size = 12
        self.res_text.font = pg.font.SysFont('Courier New', 12)
        self.res_text.pos.x += 56
        self.res_text.process(160)
        self.options.add_el(self.res_text)

        self.fov_polz = Polzunok(Vec2(128,128),64)
        self.fov_polz.pos.x += 64
        self.fov_polz.pos.y -= 32
        self.fov_polz.polz_pos = 0.671
        self.options.add_el(self.fov_polz)

        self.fov_text = Indicator("FOV: ","",Vec2(116,108))
        self.fov_text.font_size = 12
        self.fov_text.font = pg.font.SysFont('Courier New', 12)
        self.fov_text.pos.x += 80
        self.fov_text.pos.y -= 32
        self.fov_text.process(90)
        self.options.add_el(self.fov_text)

        self.dist_polz = Polzunok(Vec2(128,128),64)
        self.dist_polz.pos.x -= 64
        self.dist_polz.pos.y -= 32
        self.dist_polz.polz_pos = 0.2082
        self.options.add_el(self.dist_polz)

        self.dist_text = Indicator("Render dist: ","",Vec2(116,108))
        self.dist_text.font_size = 12
        self.dist_text.font = pg.font.SysFont('Courier New', 12)
        self.dist_text.pos.x -= 64
        self.dist_text.pos.y -= 32
        self.dist_text.process(16)
        self.options.add_el(self.dist_text)

    def save_options(self):
        faf = open("config", "r+")
        strs = ""
        for i in self.options.element_list:
            if isinstance(i,Polzunok):
                strs += str(i.polz_pos) + " "
        faf.write(strs)
        faf.close()
    def load_options(self):
        faf = open("config", "r+").readlines()[0].split(' ')
        sas_count = 0
        for i in self.options.element_list:
            if isinstance(i,Polzunok):
                i.polz_pos = float(faf[sas_count])
                sas_count += 1
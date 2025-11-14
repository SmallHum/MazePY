from map import *

raypos = Vec2(1.5,1.5)
selpos = Vec2(1.5,1.5)
rayang = 0
selang = 0
lines = 160
fov = math.pi*0.5
ray_step = 0.0004

sel_block = Vec2(0,0)
sel_normal = Vec2(0,0)
selected_entity = -1
lines_list = [None]*lines

entity_r_l = []
block_height = (res.x/res.y)*math.tan(math.atan(1.5/(fov/2)))*40
final_render_list = []

def cast_selection(pl: Player, lvl: Map, reach):
    global sel_block, selected_entity, selpos, selang, sel_normal
    step = 0.01
    selpos.x = pl.pos.x
    selpos.y = pl.pos.y
    size = 0
    selang = pl.ang
    selected_entity = -1
    while (lvl.get_block(selpos) == None) and (selected_entity == -1) and (size < reach):
        selpos.x += step * math.cos(selang)
        selpos.y -= step * math.sin(selang)
        size += step
        for k in range(len(lvl.entity_list)):
            if lvl.entity_list[k].check_coll(selpos,0.2) and not isinstance(lvl.entity_list[k], Particle):
                selected_entity = k
                break
    sel_normal.x = lvl.get_normal(selpos,step).x
    sel_normal.y = lvl.get_normal(selpos,step).y
    sel_block.x = lvl.map_coords(selpos).x
    sel_block.y = lvl.map_coords(selpos).y

def raycast(r1,r2,pl: Player,lvl: Map, maxsiz, f1):
    global entity_r_l, final_render_list
    entity_r_l.clear()
    total_h = pl.height + (pl.camera_tilts*math.pow((60-abs(pl.height))/60,10))
    for l in range(r1,r2):
        raystart = Vec2(pl.pos.x + pl.shake.rotate(pl.ang).x,pl.pos.y + pl.shake.rotate(pl.ang).y)
        mapcheck = raystart.intg()
        size = 0
        rayang = math.atan((0.5*fov)-(l*fov/lines))+pl.ang
        raydir = Vec2(math.cos(rayang),-math.sin(rayang))
        try:
            step_size_1 = Vec2(1,raydir.y/raydir.x).dist()
        except ZeroDivisionError:
            step_size_1 = 99999999
        try:
            step_size_2 = Vec2(1,raydir.x/raydir.y).dist()
        except ZeroDivisionError:
            step_size_2 = 99999999
        unit_step_size = [step_size_1,step_size_2]
        step = Vec2(0,0)
        lent = [0,0]
        if raydir.x < 0:
            step.x = -1
            lent[0] = (raystart.x-mapcheck.x)*unit_step_size[0]
        else:
            step.x = 1
            lent[0] = (mapcheck.x+1-raystart.x)*unit_step_size[0]

        if raydir.y < 0:
            step.y = -1
            lent[1] = (raystart.y-mapcheck.y)*unit_step_size[1]
        else:
            step.y = 1
            lent[1] = (mapcheck.y+1-raystart.y)*unit_step_size[1]

        while lvl.get_block(mapcheck) == None and size < maxsiz:
            if lent[0] < lent[1]:
                mapcheck.x += step.x
                size = lent[0]
                lent[0] += unit_step_size[0]
            else:
                mapcheck.y += step.y
                size = lent[1]
                lent[1] += unit_step_size[1]
        raypos.x = raystart.x + (raydir.x * size) + ((0.00000001)*step.x)
        raypos.y = raystart.y + (raydir.y * size) + ((0.00000001)*step.y)
        normal = 0
        if (lvl.get_block(raypos.add(Vec2(0,0.0001))) != None) and (lvl.get_block(raypos.add(Vec2(0,-0.0001))) != None):
            normal = 1
        size_cos = size * math.cos(rayang-pl.ang)
        uv = (raypos.x+raypos.y)%1
        match(size):
            case 0:
                fog = 255
                current_rect = pg.Rect(math.floor(l*(640/lines)),0,(640/lines)+1,480)
            case _:
                fog = min(max(1-(size/maxsiz),0),1)*255
                current_rect = pg.Rect(math.floor(l*(res.x/lines)),(res.y*0.5)-(block_height/size_cos)+(total_h/size_cos),(res.x/lines),(block_height*2/size_cos))
        if l >= lines:
            break
        if lvl.get_block(raypos) == None:
            lines_list[l] = None
        else:
            image = lvl.get_texture(raypos)
            curr_texture = pg.Surface((1,image.get_size()[1]))
            curr_texture.blit(image,(-uv*image.get_size()[0],0))
            light = 0.6 + 0.4*normal
            light *= lvl.get_light(raypos.add(lvl.get_normal(raypos,0.0001)))
            if lvl.map_coords(raypos).x == sel_block.x and lvl.map_coords(raypos).y == sel_block.y and f1:
                light *= 0.5
            curr_texture.fill((fog*light,fog*light,fog*light), special_flags=pg.BLEND_RGB_MULT)
            lines_list[l] = [pg.transform.scale(curr_texture,(current_rect.size[0],current_rect.size[1])),current_rect,size]
    r_pos = pl.pos.add(pl.shake.rotate(pl.ang))
    for a in lvl.entity_list:
        if r_pos.dist_to(a.pos) > maxsiz or r_pos.dist_to(a.pos) < 0.15:
            break
        en_light = lvl.get_light(a.pos)
        if selected_entity != -1 and lvl.entity_list[clamp(selected_entity,0,len(lvl.entity_list)-1)] == a and f1:
            en_light *= 0.5
        ang_to_ent = math.atan2(-a.pos.y+r_pos.y,a.pos.x-r_pos.x)
        l = -(math.tan(ang_to_ent-pl.ang)-(fov*0.5))*res.x/fov
        fog = min(max(1-(r_pos.dist_to(a.pos)/maxsiz),0),1)*255
        en_tity_size = r_pos.dist_to(a.pos)*math.cos(ang_to_ent-pl.ang)*fov/(math.pi*0.5)
        if (ang_to_ent-pl.ang+math.pi)%(2*math.pi)-math.pi > -math.pi*0.35 and (ang_to_ent-pl.ang+math.pi)%(2*math.pi)-math.pi < math.pi*0.35:
            entity_surface = pg.transform.scale(a.sprite,(0.5*a.sprite.get_size()[0]/en_tity_size,0.5*a.sprite.get_size()[1]/en_tity_size))
            entity_surface.fill((fog*en_light,fog*en_light,fog*en_light), special_flags=pg.BLEND_RGB_MULT)
            entity_rect = (math.floor(l)-(entity_surface.get_size()[0]*0.5),(res.y*0.5)-(entity_surface.get_size()[1]*0.5)+(total_h/en_tity_size)+(a.height/en_tity_size/block_height)*block_height)
            entity_r_l += [[entity_surface,entity_rect,r_pos.dist_to(a.pos)]]
    final_render_list.clear()

    for i in lines_list:
        if i != None:
            final_render_list += [i]
    
    final_render_list += entity_r_l
    
    final_render_list_s = sorted(final_render_list, key=lambda x: x[2],reverse=True)

    for i in final_render_list_s:
        sas.blit(i[0],i[1])
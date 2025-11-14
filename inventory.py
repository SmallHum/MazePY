from assets import *
from random import randint
from random import randrange
import os

class Item:
    def __init__(self,icon,ammount: int):
        self.icon = icon
        self.ammount = ammount

class ItemAxe(Item):
    def __init__(self,ammount: int):
        super().__init__(tex_axe,ammount)

class ItemCoin(Item):
    def __init__(self,ammount: int):
        super().__init__(spr_coin,ammount)

class Inventory:
    def __init__(self,size,selected_slot):
        self.slots = [None]*size
        self.selected_slot = selected_slot
    def get_sel_item(self):
        return self.slots[self.selected_slot]
    def send_data(self,ui):
        for el in range(len(self.slots)):
            ui.element_list[el].item = self.slots[el]
            ui.element_list[el].selected = el == self.selected_slot
            ui.element_list[el].process()

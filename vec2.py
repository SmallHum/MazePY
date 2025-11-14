import math
from random import randint

class Vec2:
    def __init__(self,x: float,y: float):
        self.x = x
        self.y = y
    def dist(self):
        return math.sqrt(pow(self.x,2) + pow(self.y,2))
    def dist_to(self,a):
        return math.sqrt(pow(self.x-a.x,2) + pow(self.y-a.y,2))
    def arrayd(self):
        return [self.x,self.y]
    def tupld(self):
        return (self.x,self.y)
    def add(self,a):
        return Vec2(self.x+a.x,
                    self.y+a.y)
    def sub(self,a):
        return Vec2(self.x-a.x,
                    self.y-a.y)        
    def mult_v(self,a):
        return Vec2(self.x*a.x,
                    self.y*a.y)
    def mult(self,a: float):
        return Vec2(self.x*a,
                    self.y*a)
    def norm(self):
        if self.dist() != 0:
            return Vec2(self.x / self.dist(),self.y / self.dist())
        else:
            return Vec2(0,0)
    def rotate(self,ang):
        return Vec2((self.x*math.cos(ang)) - (self.y*math.sin(ang)),
                    -(self.x*math.sin(ang)) - (self.y*math.cos(ang)))
    def intg(self):
        return Vec2(int(self.x),int(self.y))
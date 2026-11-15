import sys,math,pygame
from classes.alvo import Alvo


vector = pygame.math.Vector2


class Elipse:
    def __init__(self,screen,width,heigth):
        self.width = width
        self.heigth = heigth
        self.screen = screen
        self.angulo = 0
        self.screenWidth,self.screenHeight = pygame.display.get_surface().get_size()


    def draw(self):
        a1 = Alvo(self.screen,[vector((self.screenWidth/2)+self.width*math.cos(self.angulo),(self.screenHeight/2)+self.heigth*math.sin(self.angulo))],5)
        self.angulo += math.pi/60
        a1.draw()
        centro = Alvo(self.screen,[vector(self.screenWidth/2,self.screenHeight/2)],5,(255,0,0))
        centro.draw()
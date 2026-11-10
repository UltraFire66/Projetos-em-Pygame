import sys,math,pygame
from classes.alvo import Alvo

vector = pygame.math.Vector2

class Estrutura:
    def __init__(self,screen,pontos,numeroDePontos,agentes,cor=(0, 255, 0)):
        self.p1 = pontos[0]
        self.p2 = pontos[1]
        self.p3 = pontos[2]
        self.p4 = pontos[3]

        self.screen = screen
        self.numeroPontos = numeroDePontos-1
        self.agentes = agentes
        self.cor = cor

    def gerarPontos(self):
        pontos = []
        x = self.p1
        y = self.p2
        valorMaxX = self.p1+self.p3
        valorMaxY = self.p2+self.p4
        saltoX = self.p3/self.numeroPontos
        saltoY = self.p4/self.numeroPontos
        while(x < (valorMaxX+saltoX)):

            while(y < valorMaxY):
                pontos.append(vector(x,y))
                y+=saltoY
            
            y = self.p2
            x += saltoX
        
        return pontos
            
    def update(self):
        pontos = self.gerarPontos()
        for i in range((self.numeroPontos+1)*self.numeroPontos):
            if(self.agentes[i].velocidade.length() <= 0.3):
                self.agentes[i].orientacao = 0
            a1 = Alvo(self.screen,[pontos[i]],6) 
            self.agentes[i].chegada(a1)
            self.agentes[i].separar([n for n in self.agentes if n!=self.agentes[i]])
            self.agentes[i].update()
            self.agentes[i].draw()

    def draw(self):
        #pygame.draw.rect(self.screen,self.cor,pygame.Rect(self.p1,self.p2,self.p3,self.p4))
        pontos = self.gerarPontos()
        for ponto in pontos:
            pygame.draw.circle(self.screen,(255,0,0),ponto,5)
        
        
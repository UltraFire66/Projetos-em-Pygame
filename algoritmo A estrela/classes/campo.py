import sys,math,pygame
sys.path.append('../func')
from func.draw_arrow import draw_arrow 

vector = pygame.math.Vector2

class campo:


    def __init__(self,screen,centro,raio,obstaculos,Tile):
        self.centro = centro
        self.raio = raio
        self.screen = screen
        self.obstaculos = obstaculos
        self.cont = 0 #contador de uso geral
        self.tile = Tile

    def andaTile(self,vel,direcao,tamTile):
    
        hipotenusa = math.sqrt(2)*tamTile

        #para andar nas direcionais, a distancia é a hipotenusa de um quadrado de lado "tamTile"
        
        if(self.cont < 10):

            #print("entrei")

            if(direcao == "noroeste"):
                self.orientacao = 5*math.pi/4
                self.centro += vector(-tamTile/10,-tamTile/10)
                self.cont+=1
                return False

            elif(direcao == "nordeste"):
                self.orientacao = 3*math.pi/4
                self.centro += vector(tamTile/10,-tamTile/10)
                self.cont+=1
                return False

            elif(direcao == "sudoeste"):
                self.orientacao = 7*math.pi/4
                self.centro += vector(-tamTile/10,tamTile/10)
                self.cont+=1
                return False

            elif(direcao == "sudeste"):
                self.orientacao = math.pi/4
                self.centro += vector(tamTile/10,tamTile/10)
                self.cont+=1
                return False

            elif(direcao == "leste"):
                self.orientacao = math.pi/2
                self.centro += vector(tamTile/10,0)
                self.cont+=1
                return False
            elif(direcao == "oeste"):
                self.orientacao = -math.pi/2
                self.centro += vector(-tamTile/10,0)
                self.cont+=1
                return False
            elif(direcao == "norte"):
                self.orientacao = math.pi
                self.centro += vector(0,-tamTile/10)
                self.cont+=1
                return False
            elif(direcao == "sul"):
                self.orientacao = 0
                self.centro += vector(0,tamTile/10)
                self.cont+=1
                return False

            
            else:
                raise ValueError('Insira uma direção válida na função andaTile')        
        else:
            self.cont=0
            return True
    
    def segueCaminho(self,caminho,tamTile):
            
        if(not caminho):
            return

        #print(caminho)

        x,y = caminho[0]

        if(x == self.tile[0]+1 and y == self.tile[1]-1):
            if(self.andaTile(1,"nordeste",tamTile)):
                self.tile = caminho[0]
                caminho.pop(0)

        elif(x == self.tile[0]+1 and y == self.tile[1]+1):
            if(self.andaTile(1,"sudeste",tamTile)):
                self.tile = caminho[0]
                caminho.pop(0)
        
        elif(x == self.tile[0]-1 and y == self.tile[1]-1):
            if(self.andaTile(1,"noroeste",tamTile)):
                self.tile = caminho[0]
                caminho.pop(0)


        elif(x == self.tile[0]-1 and y == self.tile[1]+1):
            if(self.andaTile(1,"sudoeste",tamTile)):
                self.tile = caminho[0]
                caminho.pop(0)

        elif(x == self.tile[0]):
            if(y>self.tile[1]):   #se for maior vai para o sul (valores da grid crescem de cima para baixo mas as coordenadas crescem de baixo para cima)
                if(self.andaTile(1,"sul",tamTile)):
                    self.tile = caminho[0]
                    caminho.pop(0)

            elif(y<self.tile[1]):
                if(self.andaTile(1,"norte",tamTile)):
                    self.tile = caminho[0]
                    caminho.pop(0)
        else:
            if(x>self.tile[0]):
                if(self.andaTile(1,"leste",tamTile)):
                    self.tile = caminho[0]
                    caminho.pop(0)

            elif(x<self.tile[0]):
                if(self.andaTile(1,"oeste",tamTile)):
                    self.tile = caminho[0]
                    caminho.pop(0)


    
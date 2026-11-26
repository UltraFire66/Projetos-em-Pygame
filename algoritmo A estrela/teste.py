import sys,math,pygame


from classes.alvo import Alvo
from classes.bolinha import Bolinha
from classes.triangulo import Triangulo
from classes.parede import Parede
from classes.obstaculo import Obstaculo
from func.draw_arrow import draw_arrow 


      


pygame.init()

vector = pygame.math.Vector2

clock = pygame.time.Clock()

black = 0,0,0
screen = pygame.display.set_mode((880,880))
framerate = 60



def pinta_tile(x,cor):

    

    horizontal = x%40
    
    vertical= int(x/40)


    pygame.draw.rect(screen,cor,pygame.Rect(horizontal*22,vertical*22,22,22),)

def associaAdjacentes():

    adj=[]
    
    for i in range(40):
        for j in range(40):

            atual = i*40+j
            vizinhos = []

            if(j%40 == 0):
                vizinhos.append(atual+1) #se for o primeiro, pega só o vizinho da direita
            elif(j%40 == 39):
                vizinhos.append(atual-1) #se for o ultimo, pega só o vizinho da esquerda
            else:
                vizinhos.append(atual+1) #caso contrario, pega os dois vizinhos da horizontal
                vizinhos.append(atual-1) 

            if(i%40 == 0):
                vizinhos.append(atual+40) #se for o primeiro, pega só o vizinho de baixo
            elif(i%40 == 39):
                vizinhos.append(atual-40) #se for o ultimo, pega só o vizinho de cima
            else:
                vizinhos.append(atual+40) #caso contrario, pega os dois vizinhos da vertical
                vizinhos.append(atual-40) 

            adj.append(vizinhos)

    return adj

def BFS(fila,adj,marcado,alvo,raiz):
    
    x = fila.pop(0)
    
    for j in adj[x]:
        if(marcado[j] == 0):
            fila.append(j)
            marcado[j]=1
            raiz[j]=x
            pinta_tile(j,(0,0,255))
            if(j==alvo):
                return True
    return False
    
def achaCaminho(origem,caminho,raiz):

    

    if(achaCaminho.pos != origem):
        achaCaminho.pos = raiz[achaCaminho.pos]
        caminho.append(achaCaminho.pos)
        pinta_tile(achaCaminho.pos,(0,127,0))
        return False
    else:
         return True
    
       
    
print("startou\n")



acheiAlvo = False
acheiCaminho = False
alvo = 465
origem = 820
adj = associaAdjacentes()
raiz = [-1]*1600
marcado = [0]*1600
queue = []
queue.append(origem)
marcado[origem]=1

flagInverter = True

achaCaminho.pos =alvo

caminho = [] 

t1 = Triangulo(screen,vector(451,451),10,100,3,origem)


while True:

    screen.fill((0,0,0))

    for event in pygame.event.get():
            if event.type == pygame.QUIT: sys.exit()


    x = 0
    y = 0
    for i in range(40):
        for j in range(40):
            pygame.draw.line(screen,(125,0,0),vector(x,y+22),vector(x+22,y+22))
            pygame.draw.line(screen,(125,0,0),vector(x+22,y),vector(x+22,y+22))
            x+=22
        y+=22
        x=0
    
     
    
    t1.andaTile(2,"direita")
    

    t1.draw()
    

    
    pygame.display.flip()

    clock.tick(framerate)
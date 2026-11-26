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

caminho = [alvo] 

t1 = Triangulo(screen,vector(451,451),10,100,3,origem)


while True:

    for event in pygame.event.get():
            if event.type == pygame.QUIT: sys.exit()




    '''mouse_x,mouse_y = pygame.mouse.get_pos()
    mouse = vector(mouse_x,mouse_y)
    
    agenteMouse = Triangulo(screen,mouse,15,100,3)
    agenteMouse.orientacao = math.pi*1.2
    #agenteMouse.orientacao = math.pi/2
    #criando um alvo no local onde o mouse esta
    alvoMouse = Alvo(screen,[pygame.mouse.get_pos()],10,(255,0,0)) 
    teclas = pygame.key.get_pressed()'''

    

    


    

    x = 0
    y = 0
    for i in range(40):
        for j in range(40):
            pygame.draw.line(screen,(125,0,0),vector(x,y+22),vector(x+22,y+22))
            pygame.draw.line(screen,(125,0,0),vector(x+22,y),vector(x+22,y+22))
            x+=22
        y+=22
        x=0

    
    if(not acheiAlvo):
        framerate = 100
        acheiAlvo = BFS(queue,adj,marcado,alvo,raiz)
       
    elif(not acheiCaminho):
        framerate = 20
        acheiCaminho = achaCaminho(origem,caminho,raiz)
        print(x)
    else:
        framerate = 60
        screen.fill((0,0,0))
        if(flagInverter):
            caminho2 = caminho[::-1]
            caminho2.pop(0)
            flagInverter = False
        t1.segueCaminho(caminho2)

        #imprimindo todos os quadrados marcados e o caminho na tela
        for i in range(40):
            for j in range(40):
                if(marcado[i*40+j]):
                    pinta_tile(i*40+j,(0,0,255))
                if (i*40+j) in caminho:
                    pinta_tile(i*40+j,(0,127,0))

        
    

    pinta_tile(alvo,(0,255,0))
    pinta_tile(origem,(255,0,0))

    t1.draw()
    

    
    pygame.display.flip()

    clock.tick(framerate)
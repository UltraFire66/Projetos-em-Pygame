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
screen = pygame.display.set_mode((440,440))
framerate = 120

numTiles = 40 #numero de tiles que terao em uma linha e uma coluna da tela
tamTile = math.floor(screen.get_width()/numTiles)   #tamanho de um tile(assumindo uma tela com altura e largura iguais)



def pinta_tile(x,cor):

    pygame.draw.rect(screen,cor,pygame.Rect(x[0]*tamTile,x[1]*tamTile,tamTile,tamTile),)

def pinta_grid():
    x = 0
    y = 0
    for i in range(numTiles):
        for j in range(numTiles):
            pygame.draw.line(screen,(125,0,0),vector(x,y+tamTile),vector(x+tamTile,y+tamTile))
            pygame.draw.line(screen,(125,0,0),vector(x+tamTile,y),vector(x+tamTile,y+tamTile))
            x+=tamTile
        y+=tamTile
        x=0
            

def cria_parede(marcado,esquerda,cima,espessura,altura):

    for i in range(cima,cima+altura):
        for j in range(esquerda,esquerda+espessura):
            marcado[i][j] = -1


def pinta_paredes(marcado):
    for i in range(numTiles):
        for j in range(numTiles):
            if (marcado[i][j] == -1):
                pinta_tile((i,j),(125,0,0))

def associaAdjacentes():

    adj=[]
    
    for i in range(numTiles):
        for j in range(numTiles):

            atual = i*numTiles+j
            vizinhos = []

            if(j%numTiles == 0):
                vizinhos.append(atual+1) #se for o primeiro, pega só o vizinho da direita
            elif(j%numTiles == 39):
                vizinhos.append(atual-1) #se for o ultimo, pega só o vizinho da esquerda
            else:
                vizinhos.append(atual+1) #caso contrario, pega os dois vizinhos da horizontal
                vizinhos.append(atual-1) 

            if(i%numTiles == 0):
                vizinhos.append(atual+numTiles) #se for o primeiro, pega só o vizinho de baixo
            elif(i%numTiles == 39):
                vizinhos.append(atual-numTiles) #se for o ultimo, pega só o vizinho de cima
            else:
                vizinhos.append(atual+numTiles) #caso contrario, pega os dois vizinhos da vertical
                vizinhos.append(atual-numTiles) 

            adj.append(vizinhos)

    return adj

def associaAdjacentes2():
    adj = []
    for i in range(numTiles):
        linha = []
        for j in range(numTiles):
            vizinhos = []

            #caso ideal (tile com todas as posiçoes acessíveis):
            if((i!=0 and i!=numTiles-1) and (j!=0 and j!=numTiles-1)):
                vizinhos.append((i,j+1))
                vizinhos.append((i,j-1))
                vizinhos.append((i+1,j))
                vizinhos.append((i-1,j))
                vizinhos.append((i-1,j+1))
                vizinhos.append((i+1,j+1))
                vizinhos.append((i-1,j-1))
                vizinhos.append((i+1,j-1))

            elif((i!=0 and i!=numTiles-1) and j==0):
                vizinhos.append((i,j+1))
                vizinhos.append((i+1,j))
                vizinhos.append((i-1,j))
                vizinhos.append((i-1,j+1))
                vizinhos.append((i+1,j+1))

            elif((i!=0 and i!=numTiles-1) and j==numTiles-1):
                vizinhos.append((i,j-1))
                vizinhos.append((i+1,j))
                vizinhos.append((i-1,j))
                vizinhos.append((i-1,j-1))
                vizinhos.append((i+1,j-1))

            elif((j!=0 and j!=numTiles-1) and i==0):
                vizinhos.append((i,j+1))
                vizinhos.append((i,j-1))
                vizinhos.append((i+1,j))  
                vizinhos.append((i+1,j+1))
                vizinhos.append((i+1,j-1))

            elif((j!=0 and j!=numTiles-1) and i==numTiles-1):
                vizinhos.append((i,j+1))
                vizinhos.append((i,j-1))
                vizinhos.append((i-1,j))
                vizinhos.append((i-1,j+1))
                vizinhos.append((i-1,j-1))

            elif(i == 0 and j == 0):
                vizinhos.append((i,j+1))
                vizinhos.append((i+1,j))
                vizinhos.append((i+1,j+1))

            else:
                vizinhos.append((i,j-1))
                vizinhos.append((i-1,j))
                vizinhos.append((i-1,j-1))
            linha.append(vizinhos)
        adj.append(linha)
    return adj


def BFS(fila,adj,marcado,alvo,raiz):
    #versao feita por etapas
    '''
    x = fila.pop(0)
    
    for j in adj[x[0]][x[1]]:
        if(marcado[j[0]][j[1]] == 0):
            fila.append(j)
            marcado[j[0]][j[1]]=1
            raiz[j[0]][j[1]]=x
            pinta_tile((j[0],j[1]),(0,0,255))
            if(j[0]==alvo[0] and j[1] == alvo[1]):
                return True
    return False'''

    #versao instantanea
    while(fila):
        x = fila.pop(0)
        for j in adj[x[0]][x[1]]:
            if(marcado[j[0]][j[1]] == 0):
                fila.append(j)
                marcado[j[0]][j[1]]=1
                raiz[j[0]][j[1]]=x
                pinta_tile((j[0],j[1]),(0,0,255))
                if(j[0]==alvo[0] and j[1] == alvo[1]):
                    return True

    
def achaCaminho(origem,caminho,raiz):

    if(achaCaminho.pos != origem):
        achaCaminho.pos = raiz[achaCaminho.pos[0]][achaCaminho.pos[1]]
        caminho.append(achaCaminho.pos)
        pinta_tile((achaCaminho.pos[0],achaCaminho.pos[1]),(0,127,0))
        return False
    else:
         return True
    
       
    
print("startou\n")



acheiAlvo = False
acheiCaminho = False
alvo = (20,35)
origem = (20,20)

adj = associaAdjacentes2()
marcado = [[0 for i in range(numTiles)] for j in range(numTiles)]
raiz = [[-1 for i in range(numTiles)] for j in range(numTiles)]

queue = []
queue.append(origem)
marcado[origem[0]][origem[1]]=1

cria_parede(marcado,25,10,1,20)

flagInverter = True

achaCaminho.pos = alvo

caminho = [alvo] 

#achando a origem do triangulo no sistema de coordenadas padrao a partir do sistema de grids
origem_triangulo = vector(origem[0]*tamTile + math.ceil(tamTile/2),origem[1]*tamTile + math.ceil(tamTile/2))
t1 = Triangulo(screen,origem_triangulo,5,100,3,origem)
print(origem_triangulo)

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

    

    


    '''cria_parede(marcado,16,16,15,2)
    pinta_paredes(marcado)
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
        framerate = 130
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
        pinta_paredes(marcado)

    '''
    pinta_grid()
    pinta_paredes(marcado)
    


    if(not acheiAlvo):
        framerate = 420
        acheiAlvo = BFS(queue,adj,marcado,alvo,raiz)

    elif(not acheiCaminho):
        framerate = 20
        acheiCaminho = achaCaminho(origem,caminho,raiz)

    else:
        framerate = 60
        screen.fill((0,0,0))
        if(flagInverter):
            caminho2 = caminho[::-1]
            caminho2.pop(0)
            flagInverter = False
        t1.segueCaminho(caminho2,tamTile)

        pinta_grid()

        for i in range(40):
            for j in range(40):
                if(marcado[i][j]):
                    pinta_tile((i,j),(0,0,255))
                if(i,j)in caminho:
                    pinta_tile((i,j),(0,127,0))


    pinta_tile(alvo,(0,255,0))
    pinta_tile(origem,(255,0,0))   
    t1.draw()
    

    
    pygame.display.flip()

    clock.tick(framerate)
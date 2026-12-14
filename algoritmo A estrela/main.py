import sys,math,pygame,heapq
import matplotlib.pyplot as plt
from matplotlib.colors import Normalize
from queue import PriorityQueue

from classes.alvo import Alvo
from classes.bolinha import Bolinha
from classes.triangulo import Triangulo
from classes.parede import Parede
from classes.obstaculo import Obstaculo
from func.draw_arrow import draw_arrow 

cmap = plt.get_cmap('viridis') #map que associa numeros a cores RGB




pygame.init()

pygame.font.init() 
font = pygame.font.SysFont('arial', 15)

vector = pygame.math.Vector2

clock = pygame.time.Clock()

black = 0,0,0
screen = pygame.display.set_mode((880,880))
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

def coloca_numero_tile(screen,numero,cor,tile):


    codigo = str(numero).encode("utf-8").decode("utf-8") 
    text_surface = font.render(codigo, False, cor)
    screen.blit(text_surface, ((tile[0]*tamTile)+tamTile/2-5,(tile[1]*tamTile)+tamTile/2-7))

def pinta_paredes(marcado):
    for i in range(numTiles):
        for j in range(numTiles):
            if (marcado[i][j] == -1):
                pinta_tile((i,j),(125,0,0))

def pinta_marcados(marcado,caminho,marcado2):

    for i in range(numTiles):
        for j in range(numTiles):
            if(marcado2[i][j]==2):
                pinta_tile((i,j),(255,222,33))
            if(marcado[i][j]==1):
                pinta_tile((i,j),(0,127,0))
            if(i,j)in caminho:
                pinta_tile((i,j),(0,127,0))

def associaAdjacentes_4_posicoes():

    global numTiles

    adj=[]
    
    for i in range(numTiles):
        linha=[]
        for j in range(numTiles):

            vizinhos = []

            if(j == 0):
                vizinhos.append((i,j+1)) #se for o primeiro, pega só o vizinho da direita
            elif(j == numTiles-1):
                vizinhos.append((i,j-1)) #se for o ultimo, pega só o vizinho da esquerda
            else:
                vizinhos.append((i,j+1)) #caso contrario, pega os dois vizinhos da horizontal
                vizinhos.append((i,j-1)) 

            if(i == 0):
                vizinhos.append((i+1,j)) #se for o primeiro, pega só o vizinho de baixo
            elif(i == numTiles-1):
                vizinhos.append((i-1,j)) #se for o ultimo, pega só o vizinho de cima
            else:
                vizinhos.append((i+1,j)) #caso contrario, pega os dois vizinhos da vertical
                vizinhos.append((i-1,j)) 

            linha.append(vizinhos)
        adj.append(linha)
    return adj

def associaAdjacentes_8_posicoes():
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
    
    x = fila.pop(0)
    
    for j in adj[x[0]][x[1]]:
        if(marcado[j[0]][j[1]] == 0):
            fila.append(j)
            marcado[j[0]][j[1]]=1
            raiz[j[0]][j[1]]=x
            distancia = abs(j[0]-origem[0]) + abs(j[1]-origem[1])

            pinta_tile((j[0],j[1]),(0,0,255))
            coloca_numero_tile(screen,distancia,(255,255,255),(j[0],j[1]))
            if(j[0]==alvo[0] and j[1] == alvo[1]):
                return True
    return False

    #versao instantanea
    '''while(fila):
        x = fila.pop(0)
        for j in adj[x[0]][x[1]]:
            if(marcado[j[0]][j[1]] == 0):
                fila.append(j)
                marcado[j[0]][j[1]]=1
                raiz[j[0]][j[1]]=x
                pinta_tile((j[0],j[1]),(0,0,255))
                if(j[0]==alvo[0] and j[1] == alvo[1]):
                    return True'''

def Greedy(fila,adj,marcado,alvo,raiz,origem,marcado2):
    Greedy.cor += 10
    pontox,pontoy = fila.pop(0)

    while(marcado[pontox][pontoy]!=0 or (pontox==-1 or pontox==40) or (pontoy==-1 or pontoy==40) ):     #confere se o ponto atual ja foi visitado, se nao foi, marca ele e esvazia a fila
        if(not fila):
            raise ValueError('Não existe um caminho do agente para o alvo')
        else:
            pontox,pontoy = fila.pop(0)
    else:
        marcado[pontox][pontoy] = 1
        anteriorx,anteriory = Greedy.anterior
        raiz[pontox][pontoy] = (anteriorx,anteriory)
        Greedy.anterior = (pontox,pontoy)
        while(fila):
            fila.pop(0)


    if(pontox == alvo[0] and pontoy  == alvo[1]): #se for o alvo, retorna true
        fila = []
        fila.append((origem[0]+1,origem[1]))
        fila.append((origem[0]-1,origem[1]))
        fila.append((origem[0],origem[1]+1))
        fila.append((origem[0],origem[1]-1))
        return True
    
    for j in adj[pontox][pontoy]:

        norm = Normalize(vmin=0, vmax=255)

        cor = cmap(norm(Greedy.cor), bytes=True)[:3]

        pinta_tile((j[0],j[1]),cor)
        if(marcado[j[0]][j[1]] != -1 and marcado[j[0]][j[1]] != 1):
            marcado2[j[0]][j[1]] = 2
    
    dx = alvo[0] - pontox
    dy = alvo[1] - pontoy

    if(abs(dx)>abs(dy)):
        if(dx<0):

            fila.append((pontox-1,pontoy))
            if(dy<0):
                fila.append((pontox,pontoy-1))
                fila.append((pontox,pontoy+1))
            else:
                fila.append((pontox,pontoy+1))
                fila.append((pontox,pontoy-1))
                
            fila.append((pontox+1,pontoy))
        else:                               #dx>0

            fila.append((pontox+1,pontoy))
            if(dy<0):
                fila.append((pontox,pontoy-1))
                fila.append((pontox,pontoy+1))
            else:
                fila.append((pontox,pontoy+1))
                fila.append((pontox,pontoy-1))

            fila.append((pontox-1,pontoy))
    else:
        if(dy<0):
            fila.append((pontox,pontoy-1))

            if(dx>0):
                fila.append((pontox+1,pontoy))
                fila.append((pontox-1,pontoy))
            else:
                fila.append((pontox-1,pontoy))
                fila.append((pontox+1,pontoy))

            fila.append((pontox,pontoy+1))

        else:
            fila.append((pontox,pontoy+1))

            if(dx>0):
                fila.append((pontox+1,pontoy))
                fila.append((pontox-1,pontoy))
            else:
                fila.append((pontox-1,pontoy))
                fila.append((pontox+1,pontoy))

            fila.append((pontox,pontoy-1))

    return False

def A_estrela(fila,adj,marcado,custo,alvo,raiz,origem):

    global screen
    
    if(frontier.empty()):
        raise ValueError('Não existe um caminho do agente para o alvo (fila de prioridade vazia)')

    a = fila.get()
    atual = a[-1]
    prioridade = a[0]
   
    marcado[atual[0]][atual[1]] = prioridade   
    pinta_tile((atual[0],atual[1]),(255,255,33))
    coloca_numero_tile(screen,prioridade,(0,0,0),atual)

    if(atual == alvo):
        return True
    
    for j in adj[atual[0]][atual[1]]:
        novo_custo = custo[atual[0]][atual[1]] + 1
        if(marcado[j[0]][j[1]] != -1 and novo_custo < custo[j[0]][j[1]]):

            pinta_tile((j[0],j[1]),(0,127,0))

            custo[j[0]][j[1]] = novo_custo
            distancia = abs(j[0]-alvo[0]) + abs(j[1]-alvo[1])
            prioridade = novo_custo + distancia
            fila.put((prioridade, distancia, j))
            raiz[j[0]][j[1]] = atual

    return False

def achaCaminho(origem,caminho,raiz):

    if(achaCaminho.pos != origem):
        achaCaminho.pos = raiz[achaCaminho.pos[0]][achaCaminho.pos[1]]
        caminho.append(achaCaminho.pos)
        pinta_tile((achaCaminho.pos[0],achaCaminho.pos[1]),(18,10,143))
        return False
    else:
         return True


def achaCaminho_A_Estrela(origem,caminho):

    if(achaCaminho.pos != origem):
        achaCaminho.pos = raiz[achaCaminho.pos[0]][achaCaminho.pos[1]]
        caminho.append(achaCaminho.pos)
        pinta_tile((achaCaminho.pos[0],achaCaminho.pos[1]),(18,10,143))
        return False
    else:
        return True
   

def reseta_marcado(origem,alvo):

    global marcado

    for i in range(numTiles):
        for j in range(numTiles):
           if (i,j) != origem and marcado[i][j] > 0:
                marcado[i][j] = 0
        
def reseta_dados():
    screen.fill((0,0,0))
    global acheiAlvo, acheiCaminho, caminho, queue, raiz, marcado2,frontier,custo

    acheiAlvo = False
    acheiCaminho = False
    reseta_marcado(origem,alvo)
    marcado2 = [[0 for i in range(numTiles)] for j in range(numTiles)]
    raiz = [[-1 for i in range(numTiles)] for j in range(numTiles)]
    queue = []
    queue.append((origem[0]+1,origem[1]))
    queue.append((origem[0]-1,origem[1]))
    queue.append((origem[0],origem[1]+1))
    queue.append((origem[0],origem[1]-1))
    frontier = PriorityQueue()
    frontier.put((0, origem))
    Greedy.anterior = (origem[0],origem[1])
    marcado[origem[0]][origem[1]]=1
    achaCaminho.pos = alvo
    caminho = [alvo]
    custo = [[math.inf] * numTiles for _ in range(numTiles)]
    custo[origem[0]][origem[1]] = 0

def localizaTileMouse():

    global origem,marcado,alvo

    mouse_x,mouse_y = pygame.mouse.get_pos()

    mouse_x=math.floor(mouse_x/tamTile)
    mouse_y=math.floor(mouse_y/tamTile)

    x = mouse_x%numTiles
    y = mouse_y%numTiles
    #pinta_tile((x,y),(211,211,211))

    teclas = pygame.key.get_pressed()

    q,w,e = pygame.mouse.get_pressed(num_buttons=3)

    if(teclas[pygame.K_LCTRL] and q):
        origem = (x,y)
        
        reseta_dados()

    elif(teclas[pygame.K_LSHIFT] and q):
        alvo = (x,y)
        reseta_dados()

    elif(q):
        marcado[x][y] = -1
        screen.fill((0,0,0))
        reseta_dados()

    elif(e):
        marcado[x][y] = 0
        reseta_dados()



print("startou\n")



acheiAlvo = False
acheiCaminho = False
alvo = (20,35)
origem = (20,20)

adj = associaAdjacentes_4_posicoes()


queue = []
frontier = PriorityQueue()

#queue.append((origem[0]+1,origem[1]))
#queue.append((origem[0]-1,origem[1]))
#queue.append((origem[0],origem[1]+1))
#queue.append((origem[0],origem[1]-1))
#Greedy.cor = 1


#queue.append(origem)           #usado no BFS
frontier.put((0, origem))         #usado no BFS



marcado = [[0 for i in range(numTiles)] for j in range(numTiles)] #marcado guarda a posicao da origem, alvo e paredes
marcado2 = [[0 for i in range(numTiles)] for j in range(numTiles)] #marcado 2 guarda a posicao das buscas
raiz = [[-1 for i in range(numTiles)] for j in range(numTiles)]
custo = [[-1 for i in range(numTiles)] for j in range(numTiles)] #guarda o custo para chegar até aquele tile


#cria_parede(marcado,25,10,1,20)

flagInverter = True


achaCaminho.pos = alvo

caminho = [alvo]

#achando a origem do triangulo no sistema de coordenadas padrao a partir do sistema de grids
origem_triangulo = vector(origem[0]*tamTile + math.ceil(tamTile/2),origem[1]*tamTile + math.ceil(tamTile/2))
t1 = Triangulo(screen,origem_triangulo,10,100,3,origem)
#print(origem_triangulo)

reseta_dados()

while True:

    #reseta_dados()
    

    for event in pygame.event.get():
            if event.type == pygame.QUIT: sys.exit()

    #screen.fill((0,0,0))

    pinta_grid()
    
    
    
    
    if(not acheiAlvo):
        framerate = 80
        #acheiAlvo = BFS(queue,adj,marcado,alvo,raiz)
        #while(not acheiAlvo):
        acheiAlvo = A_estrela(frontier,adj,marcado,custo,alvo,raiz,origem)
        #acheiAlvo = Greedy(queue,adj,marcado,alvo,raiz,origem,marcado2)


     

    elif(not acheiCaminho):
        framerate = 20
        #while(not acheiCaminho):
        #acheiCaminho = achaCaminho(origem,caminho,raiz)
        acheiCaminho = achaCaminho(origem,caminho,raiz)


    #parte de fazer o agente seguir o caminho
    
    '''else:
        framerate = 60
        screen.fill((0,0,0))
        if(flagInverter):
            caminho2 = caminho[::-1]
            caminho2.pop(0)
            flagInverter = False
        t1.segueCaminho(caminho2,tamTile)

        pinta_grid()

        '''

    #pinta_marcados(marcado,caminho,marcado2)
    pinta_paredes(marcado)
    pinta_tile(alvo,(0,255,0))
    pinta_tile(origem,(255,0,0))   
    localizaTileMouse()
    #t1.draw()

    

    

    
    pygame.display.flip()

    clock.tick(framerate)
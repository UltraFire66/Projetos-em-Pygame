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
screen = pygame.display.set_mode((500,500))
framerate = 40

print("startou\n")




a1 = Alvo(screen,[vector(30,30),vector(400,400),(30,400),(400,30)],7,(0,255,0))

p1 = Parede(screen,150,70,180,200,3)
o1 = Obstaculo(screen,(250,250),200,5)

t1 = Triangulo(screen, vector(350,250), 15, 100, 5)
t1.velocidade = vector(3, 1)

t2 = Triangulo(screen, vector(390,270), 15, 100, 5)
t2.velocidade = vector(3, 1)

t3 = Triangulo(screen, vector(150,250), 15, 100, 5)
t3.velocidade = vector(3, 1)

t4 = Triangulo(screen, vector(290,250), 15, 100, 5)
t4.velocidade = vector(3, 1)

t5 = Triangulo(screen, vector(350,160), 15, 100, 5)
t5.velocidade = vector(3, 1)

agentes = [t1,t2,t3,t4,t5]


iniciar = True #trocar pra false caso queira que o jogo inicie quando clique espaço



while True:

    for event in pygame.event.get():
                if event.type == pygame.QUIT: sys.exit()


    if(iniciar):

        mouse_x,mouse_y = pygame.mouse.get_pos()
        mouse = vector(mouse_x,mouse_y)
        
        agenteMouse = Triangulo(screen,mouse,15,100,3)
        #agenteMouse.orientacao = math.pi*1.2
        #agenteMouse.orientacao = math.pi/2
        #criando um alvo no local onde o mouse esta
        alvoMouse = Alvo(screen,[pygame.mouse.get_pos()],10,(255,0,0)) 
        teclas = pygame.key.get_pressed()

        screen.fill(black)

        o1.draw()

        for agente in agentes:   
            agente.aceleracao = agente.repulsaoBorda(o1)  # "=" para não acumular entre frames
            agente.separar([n for n in agentes if n!=agente])
            agente.update()
            agente.draw()

        
        
        pygame.display.flip()

    clock.tick(framerate)
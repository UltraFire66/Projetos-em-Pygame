import sys,math,pygame,random
from datetime import datetime
sys.path.append('../func')
from func.draw_arrow import draw_arrow
from classes.alvo import Alvo

vector = pygame.math.Vector2

class Triangulo:

    def __init__(self,screen,centro,tamanho,raioDeteccao,velocidadeMax):
        self.screen = screen
        self.centro = centro
        self.orientacao = math.pi #começa com o triangulo apontado para cima
        self.velocidade = vector(0,0)
        self.rotacao = 0
        self.aceleracao = vector(0,0)
        self.aceleracaoMax = 2
        self.acelAngular = 0
        self.acelAngularMax = math.pi/20
        self.tamanho = tamanho
        self.raioDeteccao = raioDeteccao
        self.velocidadeMax = velocidadeMax
        self.rotacaoMax = math.pi/10
        #raio de um circulo que passa nas 3 pontas dele
        self.raio = 20
        #orientação referente a função wander, que precisa se manter estatica entre iterações
        self.orientacaoVagar = 0
        self.screenWidth,self.screenHeight = pygame.display.get_surface().get_size()
      
        



    def limitar_vel(self):
        if(self.velocidade.length() > self.velocidadeMax):
            self.velocidade = self.velocidade.normalize()
            self.velocidade *= self.velocidadeMax


    def limitar_acel(self):
        if(self.aceleracao.length() > self.aceleracaoMax):
            self.aceleracao = self.aceleracao.normalize()
            self.aceleracao *= self.aceleracaoMax

    def limitar_rot(self):
        if(abs(self.rotacao) > self.rotacaoMax):
            if(self.rotacao > 0):
                self.rotacao = self.rotacaoMax
            else:
                self.rotacao = -self.rotacaoMax

    def limitar_acel_Angular(self):
            if(abs(self.acelAngular) > self.acelAngularMax):
                if(self.acelAngular > 0):
                    self.acelAngular = self.acelAngularMax
                else:
                    self.acelAngular = -self.acelAngularMax
            

    def OrientacaoVel(self):
        if(self.velocidade.length() > 2):
            self.alinhar(math.atan2(self.velocidade.x,self.velocidade.y))
        else:
         
            self.rotacao = 0
            self.acelAngular = 0

    def encontraDistanciaParede(self,pos,parede):
        pontoParede = vector(0,0) 
                    
        if(pos.x < parede.p1 + parede.p3 and pos.x > parede.p1): #se horizontalmente o agente estiver entre as pontas da parede, deve olhar pra sua propria posicao horizontal
            pontoParede.x = pos.x
        elif(pos.x > parede.p1 + parede.p3): #se estiver mais à direita, deve olhar para a ponta direita 
            pontoParede.x = parede.p1 + parede.p3
        else:                                                  #se estiver mais à esquerda, deve olhar para a ponta esquerda
            pontoParede.x = parede.p1


        #valem os mesmos comentarios em relação a altura do agente e a parede
        if(pos.y < parede.p2 + parede.p4 and pos.y > parede.p2): 
            pontoParede.y = pos.y
        elif(pos.y > parede.p2 + parede.p4): 
            pontoParede.y = parede.p2 + parede.p4
        else:                                                  
            pontoParede.y = parede.p2

        
        distanciaParede =  pos - pontoParede
        dupla = (distanciaParede,pontoParede)
        return dupla

    def encontraLadoParede(self,parede):

        #agente se encontra à esquerda da parede, então olha para a reta esquerda dela
        if(self.centro.x < parede.p1):
            C = vector(parede.p1,parede.p2)
            D = vector(parede.p1,parede.p2+parede.p4)
            lados = (C,D)
            #draw_arrow(self.screen,C,D,(0,255,0),(0,255,0))
            return lados
        
        #se estiver à direita, olha para a reta da direita
        elif(self.centro.x > (parede.p1+parede.p3)):
            C = vector(parede.p1+parede.p3,parede.p2)
            D = vector(parede.p1+parede.p3,parede.p2+parede.p4)
            lados = (C,D)
            #draw_arrow(self.screen,C,D,(0,255,0),(0,255,0))
            return lados
        
        #se encontra entre os dois lados parede, resta saber se está abaixo ou acima dela. Checa se está acima e retorna reta de cima
        elif(self.centro.y < (parede.p2)):
            C = vector(parede.p1,parede.p2)
            D = vector(parede.p1+parede.p3,parede.p2)
            lados = (C,D)
            #draw_arrow(self.screen,C,D,(0,255,0),(0,255,0))
            return lados

        #por fim, retorna a reta de baixo
        else:
            C = vector(parede.p1,parede.p2+parede.p4)
            D = vector(parede.p1+parede.p3,parede.p2+parede.p4)
            lados = (C,D)
            #draw_arrow(self.screen,C,D,(0,255,0),(0,255,0))
            return lados

    def produtoVetorial(self,v1,v2):

        return (v1.x*v2.y)-(v1.y*v2.x)


        

    #persegue o mouse (ou um alvo) com velocidade maxima e com orientação baseada na velocidade
    def procurar(self,alvo):

        distancia = alvo.centro - self.centro
        if(distancia != 0):
            direcao = distancia.normalize()

        if(distancia.length() < alvo.raio):
            self.velocidade = vector(0,0)
            self.aceleracao = vector(0,0)
            self.rotacao = 0
            self.acelAngular = 0
            return 0

        self.aceleracao = self.aceleracaoMax * direcao
        

 
    #foge do mouse (ou um alvo) com velocidade maxima e com orientação baseada na velocidade
    def fugir(self,alvo):
    
        mouse_x,mouse_y = pygame.mouse.get_pos()

        self.velocidade = self.centro - alvo

        self.limitar_vel()
        self.OrientacaoVel()
        
        
        self.centro += self.velocidade


    #vaga pela tela randomicamente em velocidade constante
    def vagar(self):
        random.seed(datetime.now().timestamp())
        #anda com velocidade máxima na posição em que está orientado
        direcao = vector(math.sin(self.orientacao),math.cos(self.orientacao))
        self.velocidade = self.velocidadeMax * direcao

        #olha para uma nova posição randomicamente
        self.rotacao = random.uniform(-1, 1) * self.rotacaoMax
        
        #atualiza posicao e orientação
        if((self.centro+self.velocidade).x < self.screenWidth and (self.centro+self.velocidade).x > 0):
            self.centro.x += self.velocidade.x

        if((self.centro+self.velocidade).y < self.screenWidth and (self.centro+self.velocidade).y > 0):
            self.centro.y += self.velocidade.y
        
        
        self.orientacao += self.rotacao


    #chega a um dado alvo, desacelerando e parando ao chegar perto dele
    def chegada(self,alvo):

        # tempo que a velocidade tem para se tornar a velocidade alvo por meio de desaceleração
        tempo = 0.2

        # descobre a direção e distância para o alvo
        distancia = alvo.centro - self.centro
        direcao = distancia.normalize()
        

        #se ja estiver no alvo, não faz nada
        if(distancia.length() < alvo.raio):
            self.velocidade = vector(0,0)
            self.aceleracao = vector(0,0)
            self.acelAngular = 0
            self.rotacao = 0
            return 0

        #se alvo não estiver no raio de detecção, usa velocidade máxima
        if(distancia.length() > self.raioDeteccao):
            velalvo = self.velocidadeMax

        else:
            velalvo = self.velocidadeMax * distancia.length()/self.raioDeteccao

        velalvo *= direcao


        self.aceleracao = (velalvo - self.velocidade)/tempo
        self.limitar_acel()

        #alterando a orientação para sempre olhar para o alvo
        #self.alinhar(math.atan2(distancia.x,distancia.y))


    def alinhar(self,alvo):

        # tempo que a rotação tem para se tornar a rotação alvo por meio de aceleração
        tempo = 10

        #determina a distancia em que a rotação começara a diminuir para alcançar a orientação exata
        raioDeLentidao = math.pi/2

        
        ori = alvo - self.orientacao

        #precisamos mapear esse valor da orientação para o intervalo de [-pi,pi]
        if(ori > 0):
            while(ori > math.pi):
                ori -= 2*math.pi
        else:
            while(ori < (-math.pi)):
                ori += 2*math.pi

        

        #se os dois já estiverem alinhados, não faz nada
        if(abs(ori)< math.pi/20):
            self.rotacao = 0
            self.acelAngular = 0
            return 0

        #se não está no raio de lentidão, usa rotação máxima
        if(abs(ori) > raioDeLentidao):
            if(ori > 0):
                rotacaoAlvo = self.rotacaoMax
            else:
                rotacaoAlvo = -self.rotacaoMax


        #se está, escalona uma rotação
        else:
            rotacaoAlvo = self.rotacaoMax * ori/raioDeLentidao

        self.acelAngular = (rotacaoAlvo - self.rotacao)/tempo
        self.limitar_acel_Angular()

    def IgualarVelocidade(self,alvo):
        #tempo em que o agente atual irá se equiparar à velocidade do alvo
        tempoAlvo = 0.2  

        self.aceleração = (alvo.velocidade - self.velocidade)/tempoAlvo
        self.limitar_acel()

    
    def perseguir(self,alvo):

        #tempo máximo de predição, se não conseguir alcançar o alvo dentro desse tempo, usa aceleração máxima
        predicaoMax = 0.5    

        distancia = alvo.centro - self.centro

        if(self.velocidade.length() < (distancia.length()/predicaoMax)):
            predicao = predicaoMax
        else:
            predicao = (distancia.length()/self.velocidade.length())

        localAlvo = alvo.centro + (alvo.velocidade * predicao)

        alvoProcurar = Alvo(self.screen,[localAlvo],5,(0,0,0))

        self.procurar(alvoProcurar)


    #algoritmo de vagar melhorado para funcionar com novas funções e aceleração
    def vagar2(self):

        random.seed(datetime.now().timestamp())

        #raio e offset do circulo de vagar
        raioVagar = self.raio+10
        offset = self.raio+5

        #cria o circulo de vagar na direção em que o agente está orientado
        orientacaoAgente = vector(math.sin(self.orientacao),math.cos(self.orientacao))

        centroCirculoVagar = self.centro+(orientacaoAgente*offset)

      


        #pygame.draw.circle(self.screen,(255,0,0),centroCirculoVagar,raioVagar,5)


        #guarda a maxima taxa em que a orientação pode mudar em um dado frame
        taxaMudanca = math.pi/4

        #move o alvo dentro do circulo vagar um numero aleatorio de vezes
        self.orientacaoVagar += random.uniform(-1, 1) * taxaMudanca

        orientacaoAlvo = self.orientacao + self.orientacaoVagar

        alvoVagar = centroCirculoVagar + (raioVagar * vector(math.sin(orientacaoAlvo),math.cos(orientacaoAlvo)))

        #a1 = Alvo(self.screen,[alvoVagar],7)
        
        #a1.draw()

        self.aceleracao += self.aceleracaoMax * vector(math.sin(orientacaoAlvo),math.cos(orientacaoAlvo))

    
    def separar(self,agentes):

        #define quando o agente vai começar a receber a repulsão do outro agente
        limite = self.raio+30
        k = 550

        #para cada agente fornecido
        for agente in agentes:
            #descobre a distancia entre eles
            distancia = (agente.centro) - (self.centro)
            distanciaEntre =  distancia.length() - (self.raio + agente.raio)


            if(distanciaEntre < 0 and distancia.length() != 0):
                distanciaEntre = -distanciaEntre
                direcao = distancia.normalize()
                #dividindo a distancia por dois pois a correção é feita uma vez por cada agente
                self.centro -= (distanciaEntre/2) * direcao 

            if(distanciaEntre < limite  and distanciaEntre != 0 and distancia.length() != 0):
                #print("entrei aqui, a acel de repulsao eh : ")
                direcao  = distancia.normalize()
                #gera força (aceleração) de repulsão
                repulsao = k/(distancia.length()*distancia.length())
                #print(str(k) + " sobre " + str(distancia.length()*distancia.length()) + " eh " + str(repulsao))
                #print(distancia.length())
                self.aceleracao -= repulsao*direcao


    def evitarColisao(self,agentes):

        menorTempo = 200
        primeiroAgente = None #Começa supondo que não existe um alvo para desviar

        #o objetivo desse for é encontrar com qual agente este vai colidir primeiro
        for agente in agentes:

            #calcula tempo até a colisão
            dp = agente.centro - self.centro

            if(dp.length() > 120): return None

            dv = agente.velocidade - self.velocidade

            if(dv.length() == 0):
                continue
            
            tempoColisao =  - (dp * dv)/(dv.length()*dv.length())

            #checa se vai ter uma colisao
            distancia = dp.length()
            separacaoMinima = distancia - (dv.length() * menorTempo)

            #se essa separação for maior que a soma do raio dos dois, eles não vão colidir, então passa para o próximo agente
            if(separacaoMinima > (self.raio + agente.raio)):
                continue

            #caso o agente vá colidir com este e no menor tempo, guarda as informações dele
            
            if(tempoColisao > 0 and tempoColisao < menorTempo ):
                menorTempo = tempoColisao
                primeiroAgente = agente
                primeiroSeparacaoMinima = separacaoMinima
                primeiroDistancia = distancia
                primeiroDp = dp
                primeiroDv = dv

        if not primeiroAgente: return None

        #se ja esta colidindo, foge de onde está
        if(primeiroSeparacaoMinima <= 0 or primeiroDistancia < (self.raio + primeiroAgente.raio)):
            dp = primeiroDp
            #pygame.draw.circle(self.screen,(255,0,0),dp,5)

        #se não, caucula onde terá colisao e evita ela
        else:
            dp = primeiroDp + (primeiroDv * menorTempo)
            #pygame.draw.circle(self.screen,(255,0,0),self.centro+dp,5)

        #evita o alvo
        dp = dp.normalize()

     
        if(dp == self.velocidade.normalize()):
          self.vagar2()  
        else:
            self.aceleracao = -self.aceleracaoMax*dp
        #self.alinhar(math.atan2(self.velocidade.x,self.velocidade.y))
        

    def evitaParede(self,paredes):

        #distancia que o agente manterá de uma parede
        distanciaMinima = 40

        #distancia do raio que o agente dispara de seu centro para detectar paredes proximas (serve de sensor)
        
        orient = vector(math.sin(self.orientacao),math.cos(self.orientacao))
        raycastCentro = (self.raio+37)*orient
        raycastDireita = (self.raio+37)*orient.rotate(45)
        raycastEsquerda = (self.raio+37)*orient.rotate(-45)
        

        
        draw_arrow(self.screen,self.centro+(self.raio*orient),self.centro + raycastCentro,(0,0,255),(0,0,255))
        draw_arrow(self.screen,self.centro+(self.raio*orient.rotate(45)),self.centro + raycastDireita,(0,0,255),(0,0,255))
        draw_arrow(self.screen,self.centro+(self.raio*orient.rotate(-45)),self.centro + raycastEsquerda,(0,0,255),(0,0,255))

        for parede in paredes:

            #checa se o alvo vai colidir com a parede supondo que ele vá continuar se movendo com velocidade constante
            checaColisaoCentro = self.encontraDistanciaParede(self.centro+(self.raio*orient)+raycastCentro,parede)
            checaColisaoDireita = self.encontraDistanciaParede(self.centro+(self.raio*orient.rotate(45))+raycastDireita,parede)
            checaColisaoEsquerda = self.encontraDistanciaParede(self.centro+(self.raio*orient.rotate(-45))+raycastEsquerda,parede)
            normal = self.encontraDistanciaParede(self.centro,parede)
            if(normal.length()>0):
                normal = normal.normalize()
            
            #agente colidirá com a parede
            if(checaColisaoCentro.length() == 0):

                #checando se está na condição do minimo comum
                #if((normal-orient).length()<2):
                    print("entrei")
                    #self.vagar2()
                    #self.orientacao += math.pi/20
                    #posicaoAlvo = (self.centro+raycastCentro) + distanciaMinima*normal
                    #posicaoAlvo.y += 10
                #else:
                    #criando o alvo e delegando para a função procurar
                    posicaoAlvo = (self.centro+raycastCentro) + distanciaMinima*normal
                    
                    #desenhando a seta da força normal
                    draw_arrow(self.screen,self.centro+(raycastCentro),posicaoAlvo,(144,233,255),(144,233,255))

                    a1 = Alvo(self.screen,[posicaoAlvo],7,(0,255,0))
                    a1.draw()
                    self.procurar(a1)
                
            #agente colidirá com a parede
            elif(checaColisaoEsquerda.length() == 0):
                #criando o alvo e delegando para a função procurar
                posicaoAlvo = (self.centro+raycastDireita) 
                
                #desenhando a seta da força normal
                draw_arrow(self.screen,self.centro+(raycastDireita),posicaoAlvo,(144,233,255),(144,233,255))

                a1 = Alvo(self.screen,[posicaoAlvo],7,(0,255,0))
                a1.draw()
                self.procurar(a1)


            #agente colidirá com a parede
            elif(checaColisaoDireita.length() == 0):
                #criando o alvo e delegando para a função procurar
                posicaoAlvo = (self.centro+raycastEsquerda) 
                
                #desenhando a seta da força normal
                draw_arrow(self.screen,self.centro+(raycastEsquerda),posicaoAlvo,(144,233,255),(144,233,255))

                a1 = Alvo(self.screen,[posicaoAlvo],7,(0,255,0))
                a1.draw()
                self.procurar(a1)

            self.limitar_acel()
         
            
    def evitaParedeAprimorado(self,paredes):
    
        #distancia que o agente manterá de uma parede
        distanciaMinima = 40
        raioDeColisaoComParede = self.raio+5

        #desenha o circulo com o raio de colisao ao redor do agente
        #pygame.draw.circle(self.screen,(255, 0, 0),self.centro,raioDeColisaoComParede,3)

    

        #distancia do raio que o agente dispara de seu centro para detectar paredes proximas (serve de sensor)
        
        orient = vector(math.sin(self.orientacao),math.cos(self.orientacao))
        raycastCentro = (self.raio+37)*orient
        raycastDireita = (self.raio+37)*orient.rotate(45)
        raycastEsquerda = (self.raio+37)*orient.rotate(-45)

        colidiu = False 
        
        
        
        #draw_arrow(self.screen,self.centro+(self.raio*orient),self.centro + raycastCentro,(0,0,255),(0,0,255))
        #draw_arrow(self.screen,self.centro+(self.raio*orient.rotate(50)),self.centro + raycastDireita,(0,0,255),(0,0,255))
        #draw_arrow(self.screen,self.centro+(self.raio*orient.rotate(-50)),self.centro + raycastEsquerda,(0,0,255),(0,0,255))

            



            
        for parede in paredes:

            distancia,pontoParede = self.encontraDistanciaParede(self.centro,parede)
            
            if(distancia.length()>0):
                normal = distancia.normalize()
            
            
            if(distancia.length()< raioDeColisaoComParede):
                self.centro = pontoParede+(normal*raioDeColisaoComParede)
            
            
            #conta quantos raios colidiram para tirar a media depois
            contagemPosicoes = 0

            #posicao final que o agente vai seguir, media da posicao gerada por todos os alvos
            posicaoAlvo = vector(0,0)
            A = self.centro
            B = self.centro+raycastCentro
            C,D = self.encontraLadoParede(parede)

            #checando colisao com o raio do centro do agente
            r = B-A
            s = D-C
            q = C-A
            #iniciando eles com 2 para nao entrar no if
            t = 2
            u = 2

            #evitando divisão por 0
            if(self.produtoVetorial(r,s) != 0):
                t = self.produtoVetorial(q,s)/self.produtoVetorial(r,s)
                u = self.produtoVetorial(q,r)/self.produtoVetorial(r,s)

            #caso vá colidir
            if((t>=0 and t<=1) and (u>=0 and u<=1)):
                colidiu = True 
                P = A + t*(B-A)
                    

                posicaoAlvo1 = P + distanciaMinima*normal
                contagemPosicoes +=1
                posicaoAlvo += posicaoAlvo1
                #desenha a posição do alvo e o vetor de repulsão na tela
                #draw_arrow(self.screen,P,posicaoAlvo1,(144,233,255),(144,233,255))
                #a1 = Alvo(self.screen,[posicaoAlvo1],7,(0,255,0))
                #a1.draw()
                

            #checando colisao com o raio da direita do agente
            B = self.centro+raycastDireita
            r = B-A
            s = D-C
            q = C-A
            #iniciando eles com 2 para nao entrar no if
            t = 2
            u = 2

                #evitando divisão por 0
            if(self.produtoVetorial(r,s) != 0):
                t = self.produtoVetorial(q,s)/self.produtoVetorial(r,s)
                u = self.produtoVetorial(q,r)/self.produtoVetorial(r,s)

            #caso vá colidir
            if((t>=0 and t<=1) and (u>=0 and u<=1)):
                colidiu = True 
                P = A + t*(B-A)
                
                
                #descobrindo em qual lado da parede o agente está e fazendo a repulsão para o lado oposto
                
                #agente esta nas bordas laterais
                if(C.x == D.x):
                    posicaoAlvo2 = vector(P.x,self.centro.y+raycastEsquerda.y)
                #agente esta na borda superior ou inferior
                else:
                    posicaoAlvo2 = vector(self.centro.x+raycastEsquerda.x,P.y)

                posicaoAlvo2 += distanciaMinima*normal
                contagemPosicoes +=1
                posicaoAlvo += posicaoAlvo2
                #desenha a posição do alvo e o vetor de repulsão na tela
                #draw_arrow(self.screen,P,posicaoAlvo2,(144,233,255),(144,233,255))
                #a2 = Alvo(self.screen,[posicaoAlvo2],7,(0,50,0))
                #a2.draw()
                #self.procurar(a2)

            #checando colisao com o raio da esquerda do agente
            B = self.centro+raycastEsquerda
            r = B-A
            s = D-C
            q = C-A
            #iniciando eles com 2 para nao entrar no if
            t = 2
            u = 2

            #evitando divisão por 0
            if(self.produtoVetorial(r,s) != 0):
                t = self.produtoVetorial(q,s)/self.produtoVetorial(r,s)
                u = self.produtoVetorial(q,r)/self.produtoVetorial(r,s)


            #caso vá colidir
            if((t>=0 and t<=1) and (u>=0 and u<=1)):
                colidiu = True 
                P = A + t*(B-A)

                #descobrindo em qual lado da parede o agente está e fazendo a repulsão para o lado oposto

                #agente esta nas bordas laterais
                if(C.x == D.x):
                    posicaoAlvo3 = vector(P.x,self.centro.y+raycastDireita.y)
                #agente esta na borda superior ou inferior
                else:
                    posicaoAlvo3 = vector(self.centro.x+raycastDireita.x,P.y)
                
                posicaoAlvo3 += distanciaMinima*normal
                contagemPosicoes +=1
                posicaoAlvo += posicaoAlvo3
                #desenha a posição do alvo e o vetor de repulsão na tela
                #draw_arrow(self.screen,P,posicaoAlvo3,(144,233,255),(144,233,255))
                #a3 = Alvo(self.screen,[posicaoAlvo3],7,(0,125,0))
                #a3.draw()
                #self.procurar(a3)

            if(colidiu):
                print("entrou")

                #posicaoAlvo tem a posicao media de todos os alvos
                posicaoAlvo /= contagemPosicoes
                a4 = Alvo(self.screen,[posicaoAlvo],7,(0,0,255))
                #desenha a posição do alvo na tela
                #a4.draw()
                self.procurar(a4)

  
    def flocking(self,agentes):


        #para todos os agentes na lista menos esse
        for agente in [n for n in agentes if n!=self]:
            agente.vagar()
            agente.update() 
            agente.draw()
            
    @staticmethod
    def flockingEstatico(screen,agentes,fase1,fase2,agenteMaisProximo,alvo):

        #raio do circulo que define o rebanho
        raioFlocking = 80
       
        posicaoMedia = vector(0,0)
        for agente in agentes:
            #fazendo o algoritmo de separar em todos os agentes que não são esse
            posicaoMedia += agente.centro

        posicaoMedia/=len(agentes)
        a1 = Alvo(screen,[posicaoMedia],7,(255,0,0))
        a1.draw()
        pygame.draw.circle(screen,(255, 0, 0),posicaoMedia,raioFlocking,3)

        
        
       
            
            

        #fase 1: todos os agentes se dirigem ao centro de massa
        if(fase1):
            
            for agente in agentes: 
                agente.chegada(a1)
                agente.separar([n for n in agentes if n!=agente])
                agente.update()
                agente.draw()
                 

        #fase 2: orientar todo mundo de acordo com o líder
        elif(fase2):
            print("entrei na fase 2")
            agenteMaisProximo.update()
            pygame.draw.circle(screen,(0, 0, 255),agenteMaisProximo.centro,20,3)
            agenteMaisProximo.draw()
            for agente in ([n for n in agentes if n!=agenteMaisProximo]):
                agente.orientacao = agenteMaisProximo.orientacao
                agente.update()
                agente.draw()

        #fase 3: fazer o líder vagar e todo mundo seguí-lo
        else:
            print("entrei na fase 2")
            agenteMaisProximo.chegada(alvo)
            agenteMaisProximo.update()
            agenteMaisProximo.draw()
            alvo.draw()
            pygame.draw.circle(screen,(0, 0, 255),agenteMaisProximo.centro,20,3)

            for agente in ([n for n in agentes if n!=agenteMaisProximo]):
                agente.velocidade = agenteMaisProximo.velocidade
                agente.update()
                agente.draw()

        return posicaoMedia 
            


    def flockingEmergente(self,agentes):
        raioCoesao = self.raio+65
        raioSeparacao = self.raio+20

        #imprime os circulos de coesao e separação

        #pygame.draw.circle(self.screen,(255, 0, 0),self.centro,raioCoesao,3)          
        #pygame.draw.circle(self.screen,(0, 0, 255),self.centro,raioSeparacao,3)


        #guarda quantos agentes estão no raio de coesao deste agente
        quantidadeAgentesCoesao = 0
        quantidadeAgentesSeparacao = 0
        posicaoMediaCoesao = vector(0,0)
        posicaoMediaSeparacao = vector(0,0)


        #lista para guardar os agentes que estão muito proximos e precisam se afastar do atual para nao colidir
        agentesSeparar = []
        
        #para cada agente que nao sou eu
        for agente in [n for n in agentes if n!=self]:
            distancia = agente.centro - self.centro

            #checa agentes para separação
            if(distancia.length() <= raioSeparacao):
                agentesSeparar.append(agente)

                #criando um alvo na direção oposta ao agente para evitá-lo
                if(distancia.length()!=0):
                    quantidadeAgentesSeparacao+=1
                    direcao = distancia.normalize()
                    posicaoAlvo = self.centro+(direcao)*-((raioSeparacao+self.raio)-distancia.length())
                    a = Alvo(self.screen,[posicaoAlvo],5)
                    #a.draw()
                    posicaoMediaSeparacao += posicaoAlvo
                

            #checa agentes para coesao
            elif(distancia.length() <= raioCoesao):
                posicaoMediaCoesao += agente.centro
                quantidadeAgentesCoesao+=1


        #se existe algum agente para separar, separe 
        if agentesSeparar:
            self.separar(agentesSeparar)
            posicaoMediaSeparacao /= quantidadeAgentesSeparacao
            a1 = Alvo(self.screen,[posicaoMediaSeparacao],5)
            a1.draw()
            self.procurar(a1)


        #se existe agente para coesao
        elif(posicaoMediaCoesao != vector(0,0)):
            posicaoMediaCoesao /= quantidadeAgentesCoesao
            a1 = Alvo(self.screen,[posicaoMediaCoesao],5)
            a1.draw()
            self.procurar(a1)

    def flockingEmergente2(self,agentes):
            raioCoesao = self.raio+65
            raioSeparacao = self.raio+20
    
            #imprime os circulos de coesao e separação
    
            #pygame.draw.circle(self.screen,(255, 0, 0),self.centro,raioCoesao,3)          
            #pygame.draw.circle(self.screen,(0, 0, 255),self.centro,raioSeparacao,3)
    
    
            #guarda quantos agentes estão no raio de coesao deste agente
            quantidadeAgentes = 0
            posicaoMedia = vector(0,0)

    
    
            #lista para guardar os agentes que estão muito proximos e precisam se afastar do atual para nao colidir
            agentesSeparar = []
            
            #para cada agente que nao sou eu
            for agente in [n for n in agentes if n!=self]:
                distancia = agente.centro - self.centro
    
                #checa agentes para separação
                if(distancia.length() <= raioSeparacao):
                    agentesSeparar.append(agente)
    
                #checa agentes para coesao
                elif(distancia.length() <= raioCoesao):
                    posicaoMedia += agente.centro
                    quantidadeAgentes+=1
    
    
            #se existe algum agente para separar, separe 
            if agentesSeparar:
                self.separar(agentesSeparar)
    
    
            #se existe agente para coesao
            elif(posicaoMedia != vector(0,0)):
                posicaoMedia /= quantidadeAgentes
                a1 = Alvo(self.screen,[posicaoMedia],5)
                #a1.draw()
                self.procurar(a1)

    def update(self):

        #checando se ja passou das bordas da tela
        if(self.centro.x > self.screenWidth):
            self.centro = vector(self.screenWidth,self.centro.y)

        if(self.centro.x < 0):
            self.centro = vector(0,self.centro.y)

        if(self.centro.y > self.screenHeight):
            self.centro = vector(self.centro.x,self.screenHeight)

        if(self.centro.y < 0):
            self.centro = vector(self.centro.x,0)

        #checando se passa das bordas da tela se continuar se moviementando
        if((self.centro + self.velocidade).x > 0 and (self.centro + self.velocidade).x < self.screenWidth ):
            self.centro.x += self.velocidade.x

        if((self.centro + self.velocidade).y > 0 and (self.centro + self.velocidade).y < self.screenHeight ):
            self.centro.y += self.velocidade.y
        
        self.orientacao += self.rotacao

        self.velocidade += self.aceleracao
        self.rotacao += self.acelAngular
        self.limitar_vel()     
        self.limitar_rot()
        self.OrientacaoVel()
        
    

    def draw(self):
        direcao = vector(math.sin(self.orientacao),math.cos(self.orientacao))
        post1 = self.centro + direcao*self.tamanho
        post2 = self.centro + direcao.rotate(135) * self.tamanho
        post3 = self.centro + direcao.rotate(225) * self.tamanho
        pygame.draw.polygon(self.screen,(173, 216, 230),[post1,post2,post3])
        #pygame.draw.circle(self.screen,(255, 0, 0),self.centro,self.raio,3)

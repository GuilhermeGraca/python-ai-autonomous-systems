from lib.sae.agente.accao import Accao
from .estado_agente import EstadoAgente
from lib.mod.operador import Operador
import math
class OperadorMover(Operador):
    #Realiza a interfasse operador
    """ Class Operador Mover"""
    @property
    def ang(self):
        #retorna double, read only, nao tem setter
        """"""
        return self.__ang
    
    @property
    def accao(self):
        #retorna Accao, read only, nao tem setter
        """"""
        return self.__accao
    
    def __init__(self, modelo_mundo,direccao):
        #representa uma movimentação no espaço bidimencional
        #guardar o modelo do mundo
        self.__modelo_mundo = modelo_mundo
        #O angulo é o 
        #o enumerado direção, o valor associado a cada direção é o angulo dessa direção
        self.__ang = direccao.value
        #cria instancia de accao para a direção que é passada 
        self.__accao = Accao(direccao)
        
        
    def __translacao(self, posicao, distancia, angulo):
        #desestruturação de objetos, neste caso tuplos
        # a distancia é o passo accao.passo
        x, y = posicao
        dx = round(distancia * math.cos(angulo))
        dy = -round(distancia * math.sin(angulo))
        #x = x + dx
        #y = y + dy
        nova_posicao = x + dx, y + dy
        return nova_posicao
        

    def aplicar(self, estado):
        #retorna Estado
        #Aplica um operador a um estado, para gerar o estado sucessor
        nova_posicao = self.__translacao(estado.posicao, self.__accao.passo, self.__ang)
        #é uma instancia de estado agente para a nova posicao
        novo_estado = EstadoAgente(nova_posicao)
        if novo_estado in self.__modelo_mundo:
            return novo_estado

    
    def custo(self,estado,estado_suc):
        #retorna double
        #no minimo é 1
        #se for superior a 1, então e proporcional à distancia entre a posição do estado e do estado sucessor
        return max(1, math.dist(estado.posicao, estado_suc.posicao))
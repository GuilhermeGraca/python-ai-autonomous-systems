from sae.ambiente.direccao import Direccao
from sae.ambiente.elemento import Elemento
from .operador_mover import OperadorMover
from .estado_agente import EstadoAgente
import math
from lib.plan.modelo.modelo_plan import ModeloPlan
class ModeloMundo(ModeloPlan):
    """modelomundo"""
    @property
    def alterado(self):
        """retorna bool"""
        #É read only, logo não tem setter
        return self.__alterado

    @property
    def elementos(self):
        #retorna os elementos do ambiente
        #é read only, logo não tem setter
        return self.__elementos
    
    def __init__(self):
        self.__estado = None
        self.__estados = []
        self.__elementos = {} #read only
        #criar varias instancias do operador mover no 
        #criar uma lista de operadores com varias instancia de operador mover com direção do enumerado de direcao da SAE
        self.__operadores = [OperadorMover(self, direcao) for direcao in Direccao]
        self.__alterado = False #read only

    def __contains__(self, estado):
        #implementação do operador in
        return estado in self.__estados
    #retornam informação inter respectiva:
    #não são propriedades pois vão defenir contratos de interface
    def obter_estado(self):
        #retorna um Estado
        return self.__estado
    
    def obter_estados(self):
        #retorna uma lista de estados
        return self.__estados
    def obter_operadores(self):
        #retorna uma lista de operadores
        return self.__operadores
        
    def obter_elemento(self,estado):
        #retorna um elemento
        #aceder ao dicionario de elementos atraves da posição do estado (essa posição é a chave do dicionario)
        #se não existir o estado, retorna None pois o segundo argumento do get por omissão é None  
        return self.__elementos.get(estado.posicao) 
    
    def distancia(self, estado):
        #retorna float e recebe um estadoAgente
        #dist() é um método da biblioteca math que calcula a distância ecluidiana no plano entre dois elementos
        return math.dist(estado.posicao, self.__estado.posicao)
    
    def actualizar(self, percepcao):
        # Atualizar sempre os elementos e estados
        self.__estado = EstadoAgente(percepcao.posicao)
        self.__alterado = self.__elementos != percepcao.elementos
        self.__elementos = percepcao.elementos
        self.__estados = [EstadoAgente(posicao) for posicao in percepcao.posicoes]

        
    def mostrar(self, vista):
        #retorna void
        for (posicao, elemento) in self.__elementos.items():
            #items gera uma lista de tuplos (chave, valor) do dicionario
            if elemento in [Elemento.ALVO, Elemento.OBSTACULO]:
                vista.mostrar_elemento(posicao, elemento)
        vista.marcar_posicao(self.__estado.posicao)


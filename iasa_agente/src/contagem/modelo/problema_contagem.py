#PYTHONPATH = src ; src/ficheiroatual
from lib.mod.problema import Problema
from .estado_contagem import EstadoContagem
from .operador_incremento import OperadorIncremento

#Problema representa uma função que aplicada a um estado diz se ele é o estado final ou não
#É constituida por um estado inicial, um conjunto de operadores e um estado objetivo
#Neste caso o problema é a contagem, o estado inicial é o valor inicial, o estado objetivo é o valor final
class ProblemaContagem(Problema):

    #no dominio do problema temos o valor inicial, final e os operadores/incrementos
    def __init__(self, valor_inicial, valor_final, incrementos):
        #É passado um estado de contagem passando lhe o valor inicial, tendo assim um estado inicial
        #no parametro de operadores é passado uma lista de operadores, inicializados com a classe OperadorIncremento
        super().__init__(EstadoContagem(valor_inicial),
                         [OperadorIncremento(incremento) for incremento in incrementos])
        
        self.__valor_final = valor_final #valor objetivo

    def objetivo(self, estado):
        return estado.valor >= self.__valor_final #verifica se o estado é o objetivo, ou seja, se o valor atual é maior ou igual ao valor final
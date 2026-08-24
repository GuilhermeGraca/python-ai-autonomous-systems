from lib.mod.estado import Estado
"""
Espaço de estados é o conjunto de todos os estados possíveis
 e todas as transições de estados possíveis, ou seja pode ser infinito
"""

#Estado representa a situação do problema ,
#neste caso o estado é o valor atual da contagem
class EstadoContagem(Estado):
    def __init__(self, valor):
        self.__valor = valor #de momento é publico mas devia ser privado

    #Os estados são objetos imutaveis, não podem ser alterados depois de serem criados
    @property
    def valor(self):
        return self.__valor
    
    def id_valor(self):
        #retorna inteiro
        return self.__valor # como o proprio valor já é inteiro então basta retornar o valor
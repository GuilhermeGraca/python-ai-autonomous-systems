from lib.mod.operador import Operador
from .estado_contagem import EstadoContagem

#Operador representa uma ação que produz uma transição de estado,
#neste caso o operador é o incremento
class OperadorIncremento(Operador):
    def __init__(self, incremento):
        self.incremento = incremento

    def aplicar(self, estado):
        #o novo valor é gerado através do valor atual(estado.valor) mais o incremento
        novo_valor = estado.valor + self.incremento
        return EstadoContagem(novo_valor) #estado sucessor
    
    #no caso geral o estado e o estado sucessor custumam ser necessarios mas neste caso particular não vai ser necessário
    def custo(self, estado, estado_suc):
        return (self.incremento)**2
from lib.pee.melhor_prim.heuristica import Heuristica
class HeuristicaContagem(Heuristica):
    def __init__(self, valor_final):
        self.valor_final = valor_final
        
    def h(self, estado):
        #modulo entre o valor do estado do no e o valor final da heuristica
        #metrica de proximidade ao valor final
        return abs(estado.valor - self.valor_final)
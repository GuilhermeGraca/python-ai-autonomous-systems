from ecr.prioridade import Prioridade
from .aproximar_dir import AproximarDir
from sae.ambiente.direccao import Direccao  #Enum

#Aproximar alvo é uma especialização de Hirarquia
#Aproximar alvo suprime e substitui o comportamento de Evitar Obstáculos
#Está no topo da hierarquia (é o primeiro da lista de comportamentos), pelo que é o comportamento mais prioritário
class AproximarAlvo(Prioridade):
    #O construtor de prioridade é o mesmo do comportamento composto
    def __init__(self):
        #para o caso de existir inumeras direção podemos fazer da seguinte forma
        #compreentions python
        #[AproximarDir(direcao) for direccao in Direccao]
        
        super().__init__([AproximarDir(direccao) for direccao in Direccao])
        #super().__init__([AproximarDir(Direccao.NORTE), AproximarDir(Direccao.SUL), AproximarDir(Direccao.ESTE), AproximarDir(Direccao.OESTE)])
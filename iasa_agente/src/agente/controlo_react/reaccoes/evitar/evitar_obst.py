from sae.ambiente.direccao import Direccao
from .evitar_dir import EvitarDir
from ecr.hierarquia import Hierarquia


#AproximarAlvo, Suprime e substitui o comportamento de Evitar Obstáculos (Subsunção de comportamentos)
#EvitarObst é uma especialização de Hierarquia
#EvitarObst suprime e substitui o comportamento de Explorar com memória
class EvitarObst(Hierarquia):
    def __init__(self):
        #Chama o construtor da superclasse com uma lista de comportamentos, para cada direção
        #super().__init__([EvitarDir(Direccao.NORTE), EvitarDir(Direccao.SUL), EvitarDir(Direccao.ESTE), EvitarDir(Direccao.OESTE)])
        #A lista de comportamento é gerada com um for in, o que pode ser util para o caso de haver ilimitados comportamentos
        super().__init__([EvitarDir(direccao) for direccao in Direccao])
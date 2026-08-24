#parametro resposta e atributo resposta evitar não existe
from ecr.reaccao import Reaccao
from .estimulo_obst import EstimuloObst
from .resposta_evitar import RespostaEvitar
class EvitarDir(Reaccao):
    #EvitarDir é uma especialização de Reaccao
    #EvitarDir é uma reaccao que evita obstáculos na direção indicada
    #O construtor da classe EvitarDir recebe a direção que é passada para o construtor da superclasse
    #O construtor da superclasse é chamado com o estimulo e a resposta
    #Para evitar numa direção é necessário ter um estimulo que detecta a presença de um obstáculo na direção indicada
    #E uma resposta que evita o obstáculo na direção indicada
    def __init__(self, direccao):
        super().__init__(EstimuloObst(direccao), RespostaEvitar(direccao))
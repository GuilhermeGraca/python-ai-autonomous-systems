from ecr.hierarquia import Hierarquia
from agente.controlo_react.reaccoes.aproximar.aproximar_alvo import AproximarAlvo
from agente.controlo_react.reaccoes.explorar.explorar import Explorar
from agente.controlo_react.reaccoes.evitar.evitar_obst import EvitarObst
from agente.controlo_react.reaccoes.explorar_com_memoria.explorar_com_memoria import ExplorarComMemoria

class Recolher(Hierarquia):
    def __init__(self):
        #recolher chama apenas o construtur da superclasse q recebe uma lista de comportamentos, os primeiros comportamentos da lista são os que estão mais elevandos na hierarquia
        #super().__init__([AproximarAlvo(), EvitarObst(), Explorar(0.7)])

        #Com esta arquitetura de subsunção,
        #temos comportamentos que são organizados em camadas, que representão niveis de competencia e são responsaveis pela concretização independente de um objetivo
        #O resultados de um comportamento pode ser a entrada de outro
        #Existe uma possibilidade das camadas superiores assumirem controlo sobre as inferiores, ou seja, a camada superior pode suprimir e substituir o comportamento da camada inferior
        #As camadas inferiores não têm qualquer conhecimento das camadas superiores, dai haver uma hierarquia de comportamentos
        #As camadas superiores têm conhecimento das saidas das camadas inferiores, e com isso controlam nas, seja por:
        #1. Inibição - A camada superior inibe/desactiva a comunicação entre modolos
        #2. Supressão - A camada superior suprime/desactiva o comportamento da camada inferior
        #3. Reinicio - A camada superior reinicia / repõe o estado inicial de um comportamento da camada inferior

        #O explorar com memória é mais eficiente que o explorar, pois ele tem em conta os sitios que já passou, dai estar em cima na hierarquia
        super().__init__([AproximarAlvo(), EvitarObst(),ExplorarComMemoria(), Explorar(0.7)])
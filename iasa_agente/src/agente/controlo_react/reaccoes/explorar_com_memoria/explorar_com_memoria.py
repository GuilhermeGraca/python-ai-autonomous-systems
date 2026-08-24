from lib.ecr.comportamento import Comportamento
from sae.agente.avancar import Avancar

#ExplorarComMemoria é uma especialização de Comportamento
#ExplorarComMemoria suprime e substitui o comportamento de Explorar

#Ao ter um agente reactivos com estado, podemos ter uma capacidade de  lidar com situações de falha
#como por exploração de accoes que não foram realizadas anteriormente
#Neste caso temos uma capacidade de representar dinamicas temporais
#pois o estados evolui ao longo do tempo.
#A resposta é em função não apenas de percepção atual mas tambem das memorias das percepções anteriores

#Tambem á desvantagem no uso de  agentes reactivos com estado,
#pois é necessário memoria, o que aumenta a complexiadade espacial
#Tambem é necessario manter as representações de estados, o que aumenta a complexidade computacional
#Mesmo com manutenção de estado, as arquiteturas reactivas não são capazes de fazer representações complexas,
#nem exploram formas alternativas de ação
class ExplorarComMemoria(Comportamento):
    #tem que ter garantidamente o atributo memoria
    #situação - posição e direção
    #caso ainda n tenha passado por uma situação, então explora 
    #a memoria aumenta a complexidade do programa, pode causar armadilhas para o agente, logo
    #é necessario ter um mecanismo de limpa da memoria(esquecer)

    def __init__(self, dimensao_max_memoria = 100):
        self.__dimensao_max_memoria = dimensao_max_memoria
        self.__memoria = []
        #iniciar memoria como lista vazia
    
    def activar(self, percepcao):
        #situação é um tuplo
        #situação (posicao, direcao)
        situacao = (percepcao.posicao, percepcao.direccao)

        #se não estiver na memoria, então é adicionada
        if situacao in self.__memoria:
            self.__memoria.append(situacao)
            if len(self.__memoria) > self.__dimensao_max_memoria:
                self.__memoria.pop(-1)
            #retorna uma instancia de avançar
            #As reações podem envolver não apenas percepções
            #mas tambem estados interno, neste caso a memoria
            return Avancar()
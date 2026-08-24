from ecr.comportamento import Comportamento #import absoluto, pois se está a fazer uso de uma biblioteca externa

import random
from sae.agente.rodar import Rodar
from sae.agente.avancar import Avancar
from sae.ambiente.direccao import Direccao  #Enum



#Explorar é um compurtamento de exploração  aleatória
#Dentro do objetivo principal de recolher alvo, temos uma hierarquia fixa de sub-objetivos - este é o tipo de seleção de comportamento
#O comportamento de explorar é o ultimo da hierarquia, ele suprime e substitui o comportamento de Evitar Obstáculos
#Hierarquia dos sub-objetivos: Recolher(Aproximar Alvo > EvitarObs > Explorar)
class Explorar(Comportamento):
    def __init__(self, probalidade_de_rotacao):
        #poderia se dar um valor por omissão para a probabilidade de rotação, mas neste caso não se vai colocar
        #para obrigar o utilizador a introduzir um valor, na outra situação era necessário q o utilizador lesse a documentação
        #A probabilidade de rotação e a lista de direções são inicializadas no construtor, 
        #para evitar que estejam a ser constantemente defenidas dentro do metodo ativar
        self.__probabilidade_de_rotacao = probalidade_de_rotacao
        self.__direccoes = list(Direccao)
    #Independente mente da percepção, a ação vai ser aleatória, ela apenas está aqui para implementar o contrato de comportamento
    def activar(self, percepcao):
        #retorna uma accao
        valor_aleatorio = random.random() #valor aleatório entre 0 e 1
        accao = None #Não é obrigatório em python, mas fica mais claro

        if valor_aleatorio < self.__probabilidade_de_rotacao:
            #direccao = random.choice([Direccao.NORTE, Direccao.SUL, Direccao.ESTE, Direccao.OESTE])
            direccao_aleatoria = random.choice(self.__direccoes) #Escolhe aleatóriamente uma direção
            #É preciso usar o list, pois o random.choice não aceita um enum
            accao = Rodar(direccao_aleatoria) #Ação Rodar
        else:
            accao = Avancar() # Ação Avançar

        return accao
        


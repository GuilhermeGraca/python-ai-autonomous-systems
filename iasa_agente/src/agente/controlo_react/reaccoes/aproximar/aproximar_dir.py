from ecr.reaccao import Reaccao
from .estimulo_alvo import EstimuloAlvo
from agente.controlo_react.reaccoes.resposta.resposta_mover import RespostaMover

#O agente prospetor é caracterizado por ter comportamentos que são divididos em subcomportamentos, neste projeto
#O Agente tem a capacidade de percepcionar e de avançãr em quatro direções: Norte, Sul, Este e Oeste
#pelo que para isso são necessários 4 comportamentos de aproximar direção
#para a seleção da ação dos sub-comportamentos é preciso analizar as carcteristicas dos mesmos de objetivo do comportamento composto
#por ex:
#O comportamento de aproximar direção tem como objetivo aproximar o alvo, portanto o comportamento de aproximar alvo direcional
#deve ter informação de prioridade (relativamente ao alvo detetado) e deve haver 
#uma forma de selecionar a a acao por prioridade de modo a aproximar do alvo mais proximo
class AproximarDir(Reaccao):
    #No construtor é chamdo o construtor da superclasse com o estimuloAlvo e a RespostaMover, passando a direção dos parametros
    def __init__(self, direccao):
        super().__init__(EstimuloAlvo(direccao), RespostaMover(direccao))

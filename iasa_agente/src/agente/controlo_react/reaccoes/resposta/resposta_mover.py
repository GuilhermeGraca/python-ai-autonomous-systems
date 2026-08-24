from ecr.resposta import Resposta
from sae.agente.accao import Accao
#RespostaMover é uma especialização de Resposta de modo a melhorar a modelaridade do projeto
#No UML P2-iasa-proj, RespostaMover herda de Resposta
class RespostaMover(Resposta):

    def __init__(self, direccao):
        #de acordo com o diagrama da classe resposta
        #instanciar uma ação

        #atributo publico
        super().__init__(Accao(direccao))

    


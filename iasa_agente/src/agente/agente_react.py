from sae.agente.agente import Agente
from agente.controlo_react.controlo_react import ControloReact
from agente.controlo_react.reaccoes.explorar.explorar import Explorar
from agente.controlo_react.reaccoes.recolher import Recolher

from sae import Simulador

#Os agentes reactivos são em reações

#De momento é um agente reactivo muito simplificado que apenas utiliza o comportamento de explorar
class AgenteReact(Agente):
    def __init__(self):
        super().__init__()
        #self.__comportamento = Explorar(0.7) #70% de probabilidade de rotação
        self.__comportamento = Recolher()

        self.__controlo_react = ControloReact(self.__comportamento) #O controlo reactivo recebe o comportamento

    def executar(self):
        #execução de acordo com a dinamica do agente, já realizada no P1, o UML deste metodo está representado
        #no slide 10 do powerpoint P1-iasa-proj

        #O agente utiliza do percepcionar para receber uma percepcao
        #que vai ser processada pelo controlo reativo, este retorna uma ação
        #que vai ser realizada pelo actuar
        #Ou seja:
        #O agente vai, percepcionar o ambiente processar a percepcao e vai actuar um passo de execução
        percepcao = self._percepcionar()
        accao = self.__controlo_react.processar(percepcao)
        self._actuar(accao)

#Activação do agente reativo
#Ao executar o agente reativo da seguinte forma
#impede de que o agente seja executado ao importar o módulo
#Apenas é executado quando o módulo é executado diretamente
if __name__ == "__main__":
    agente = AgenteReact()
    simulador = Simulador(1, agente)
    simulador.executar()

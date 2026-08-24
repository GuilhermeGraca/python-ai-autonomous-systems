from sae.agente.agente import Agente
from agente.controlo_delib.controlo_delib import ControloDelib
from lib.plan.plan_pee.planeador_pee import PlaneadorPEE

from sae import Simulador
#Os agentes deliberativos são baseados em Planos

#Estes tem capacidade de fazer uma simulação do futuro
#tendo assim um capacidade de antecipar

#Em uma arquitetura deliberativa, a memória tem um papel muito importante
#para gerar o comportamento do agente.
#Esta arquitetura é baseada em representações de conhecimento no dominio do problema 
#representações estas que suportam a exploração de opcoes pro simulação interna
#de modo a atingir os objetivos propostos
#objetivos estes que podem ser fixos ou gerados dinamicamente
#tendo como base processos de deliberação sobre concretizar e quais os meios a utilizar

#Logo o comportamento do agente deliberativo é gerado com base em processos de planeamento suportados por representações internas do modelo do mundo

#Deliberar - raciocinar sobre os fins
#Planear  - raciocinar sobre os meios
#Modelo do mundo - representação interna do problema

class AgenteDelib(Agente):
    def __init__(self):
        super().__init__()
        planeador = PlaneadorPEE()#inicia se uma instacia de planeadorPEE
        self.__controlo = ControloDelib(planeador) #inicia se uma instancia de controloDelib passando lhe o planeador guardado anteriormente

    def executar(self):
        percepcao = self._percepcionar()#guarda se a percessão recebida
        accao = self.__controlo.processar(percepcao) #processa se a precepcao guardando assim a accao
        self.__controlo.mostrar(self.vista) #mostra se a vista
        self._actuar(accao) #atua se sobre a accao


#Activação do agente deliberativo
#Ao executar o agente deliberativo da seguinte forma
#impede de que o agente seja executado ao importar o módulo
#Apenas é executado quando o módulo é executado diretamente
if __name__ == "__main__":
    agente = AgenteDelib()
    simulador = Simulador(4, agente, vista_modelo=True)
    simulador.executar()
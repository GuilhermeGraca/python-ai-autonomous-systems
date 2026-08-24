from ecr.resposta import Resposta
from sae.agente.rodar import Rodar
#from agente.controlo_react.reaccoes.resposta.resposta_mover import RespostaMover
#vai haver uma rotação sistemática até o agente encontrar uma saida de modo a evitar o obstaculos
class RespostaEvitar(Resposta):
    #tem q haver contacto
    #se houver contacto com o obstaculo, vai gerar uma instancia de rodar para  uma direcao 
    def activar(self, percepcao, intensidade=0):
        #eleminar redundancia por factorização ao criar a var dir_actual
        dir_actual = percepcao.direccao
        #se houver contacto com o obstaculo, então roda
        #ate encontrar uma saida
        if percepcao.contacto_obst(dir_actual):
            nova_direcao = dir_actual.rodar()
            self._accao = Rodar(nova_direcao)
            return super().activar(percepcao, intensidade)

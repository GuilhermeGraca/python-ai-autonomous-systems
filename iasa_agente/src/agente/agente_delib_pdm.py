#Agente deliberativos PDM
from sae import Simulador
from sae.agente.agente import Agente
from agente.controlo_delib.controlo_delib import ControloDelib
from lib.plan.plan_pdm.planeador_pdm import PlaneadorPDM

#Os agentes deliberativos são baseados em Planos
class AgenteDelibPDM(Agente):
#A classe AgenteDelibPDM é um agente deliberativo 
#só quem em vez de utilizar procura em espaço de estados,
# usa processos de decisão de Markov de modo a determinar a politica otima de atuação no
#ambiente do espaço bidimensional com um agente


#Alteração para que o agente volte à posição inicial foi feita no modulo do mecanismo de deliberação

    def __init__(self):
        super().__init__() #Chamamos a superclasse Agente

        #Principal diferença entre o agente deliberativo que usa procura em espaço de estados e
        #o que utiliza os processos de decisão de Markov é o planeador que é utilizado
        
        #planeador = PlaneadorPDM() #Instaciamos o planeador PDM ; gama = 0.85(default), delta_max = 1(default)
        #para o ambiente 4 temos que aumentar o gama (por exemplo para 0.95)para o agente conseguir recolher todos os estado
        planeador = PlaneadorPDM(0.95, 1) #gama a 0.95, delta_max a 1(default) 
        #O gama nunca deve ser igual a 1 pois isso significa que o agente está a valorizar igualmente todas 
        #as recompensas futuras, independentemente do quao distantes estejam no tempo. Se as cadeias de markov fossem infinitas tambem calculos infinitos
        #Se o gama for menor que 1 então as recompensas mais distantes no tempo têm menos peso

        #O parametro do delta_max indica qual o critério de tolernacia para considerar que a politica foi atingida
        #Ou seja faz o equilibrio entre precisão e desempenho no calculo da politica otima no Processo de Decisão de Markov
        #Quanto menor for o delta max mais precisa mas mais lenta será a solução  

        self.__controlo = ControloDelib(planeador) 
        #Instanciamos o controlo deliberativo e passamos lhe o planeador PDM



    #metodo executar é feito da mesma forma que o AgenteDelib
    def executar(self):
        percepcao = self._percepcionar()#guarda se a percessão recebida
        accao = self.__controlo.processar(percepcao) #processa se a precepcao guardando assim a accao
        self.__controlo.mostrar(self.vista) #mostra se a vista
        self._actuar(accao) #atua se sobre a accao

#Activação do agente deliberativo baseado em processos de decisão de Markov
#Ao executar o AgenteDelibPDM dentro do bloco if __name__ == "__main__"
#impede de que o agente seja executado ao importar o módulo
#Apenas é executado quando o módulo é executado diretamente
if __name__ == "__main__":
    agente = AgenteDelibPDM() #Em vez de utilizarmos a classe AgenteDelib, usamos a classe AgenteDelibPDM
    #simulador = Simulador(3, agente, vista_modelo=True) #Ambiente mais simples
    #No ambiente 4 é necessário um calculo muito intensivo, é possivel notar que até mesmo se mexermos a janela ela trava muito devido ao elevado numero de calculos que estão a ser efetuasdos
    simulador = Simulador(4, agente, vista_modelo=True) #Ambiente mais complexo, para isso é necessário alterar o valor do gama
    #o gama por omissão é  0.85, ou seja o agente não consegue ver sufecientemente longe no futuro
    #é necessário aumentar o gama para ver mais longe no tempo
    simulador.executar()
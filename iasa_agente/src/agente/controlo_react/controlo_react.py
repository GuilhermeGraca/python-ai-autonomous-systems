#from lib.ecr.comportamento import Comportamento

#No Controlo reativo, o processar das percepcoes é feito tendo em conta um modulo comportamental (Comportamento), que é o comportamento geral do agente, sendo este constituido por sub-comportamentos  
#Para modelar agentes reactivos é necessário haver objetivos (recolher alvos) e sub-objetivos com comportamentos associoados (aproximar, recolher, explorar, evitar obstaculos) 
class ControloReact:
    def __init__(self, comportamento):
        #Atributo privado (__)
        self.__comportamento = comportamento

    def processar(self, percepcao):
        #retorna uma accao
        #Ao utilzar o metodo activar do comportamento, passando lhe a percepcao é retornado uma ação
        return self.__comportamento.activar(percepcao)
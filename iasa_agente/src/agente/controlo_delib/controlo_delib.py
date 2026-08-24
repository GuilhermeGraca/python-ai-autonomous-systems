from agente.controlo_delib.modelo.modelo_mundo import ModeloMundo
from agente.controlo_delib.mec_delib import MecDelib
"""
Para concretizar a implementação deste agente, é utilizado um racioncinio prático:
O mesmo é orientado para a ação,
tem como elementos de suporte:
-Representação dos objectivos a atingir
-Representação das acções realizáveis
-Representação do mundo (ambiente)
decisões acerca do que fazer e como fazer
resultado são planos de ação
"""

#Este mecanismo pode ser organizado de forma modular, em que em um controlo deliberativo,
#perante as percepções obtidas do modelo do mundo/ ambiente gera a ações a realizar
class ControloDelib:
    #o agente é composto por um modelo do mundo que é utilizado pelo mecanismo de deliberação

    #O controlo deliberativo faz um processamento interno que corresponde ao ciclo de tomada de decisão
    #Este ciclo é muito dinamico

    def __init__(self, planeador):
        #O planeador é crado externamente e é injetado no no controlo deliberativo
        #iniciar o modelo do mundo
        self.__modelo_mundo = ModeloMundo()
        self.__mec_delib = MecDelib(self.__modelo_mundo)
        self.__planeador = planeador
        #Objetivos é uma lista
        self.__objetivos = None
        self.__plano = None
    
    def processar(self, percepcao):
        """"retorna accao"""
        #implementa o processo de tomada de decisão
        """Processo de tomada de decisão tem vários passo:
        1.Observar o mundo para atualiza a informação interna
        2.Atualizar o modelo do mundo, com base no que observou
        (3. Reconsiderar)
            4.Deliberar sobre o que vai fazer resultando na geração de um conjunto de objetivos
            5.Planear como fazer para alcançar o objetivo escolhido gerando assim uma ação
        6.Executar o plano"""
        #assimilar a percepcao
        self.__assimilar(percepcao)
        #se reconsiderar
        if self.__reconsiderar():
            #vai deliberar
            self.__deliberar()
            #e planear
            self.__planear()
        #e executar o plano
        return self.__executar()
    
    #O metodo __assimilar é privado, pois é um método interno do controlo deliberativo
    #que não deve ser chamado diretamente por outros modulos
    #Este metodo é responsavel por atualizar o modelo do mundo
    def __assimilar(self, percepcao):
        """retorna void"""
        
        #sobre o modelo do mundo atualiza passando a percepcao que foi recebida como argumento
        self.__modelo_mundo.actualizar(percepcao)
        
    
    def __reconsiderar(self):
        """Reconsiderar consiste em uma func booleana que 
        diz q é necessário reconsiderar o plano atual,
          se for ent temos que voltar a deliberar e a planear"""
        #retorna bolleano
        #é verdade se o modelo do mundo for alterado ou não existir plano
        #return self.__modelo_mundo.alterado or self.__plano is None
        if self.__modelo_mundo.alterado or not self.__plano:
            return True
    
    def __deliberar(self):
        #retorna void
        #ativar o mecanismo de deliberacao
        self.__objetivos = self.__mec_delib.deliberar()
    
    def __planear(self):
        #retorna void
        #O planear consiste em determinar o que fazer com base nos objetivos
        #se existir objetivos
        if self.__objetivos:
            #se não houver objetivos, não há plano
            self.__plano = self.__planeador.planear(self.__modelo_mundo, self.__objetivos)
        else:
            #se não houver objetivos, não há plano
            self.__plano = None
    
    def __executar(self):
        #retorna Accao
        #O Executar consistte em executar/fazer o plano de ação
        #se existir plano (plano tbm é uma lista)
        if self.__plano:
            #verificar o estado do agente
            estado = self.__modelo_mundo.obter_estado()
            #determinar qual o operador a executar
            operador = self.__plano.obter_accao(estado)
            #ver se existe operador
            if operador:
                return operador.accao
            else:
                #se não existir operador, houve um problema com a execução
                self.__plano = None
    
    #metodo publico ao contrario de o que mostra na arquitetura do projecto 4 de IASA
    def mostrar(self, vista):
        #retorna void
        #mostra o que está a acontecer
        vista.limpar()
        self.__modelo_mundo.mostrar(vista)
        if self.__plano:
            self.__plano.mostrar(vista)
        if self.__objetivos:
            for objetivo in self.__objetivos:
                vista.marcar_posicao(objetivo.posicao)


    def definir_objetivo(self, posicao):
        """Define um novo objetivo manualmente"""
        self._ControloDelib__objetivos = [self._ControloDelib__modelo_mundo.criar_objetivo(posicao)]
        self._ControloDelib__plano = None

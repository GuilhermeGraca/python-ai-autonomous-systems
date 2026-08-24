from sae.ambiente.elemento import Elemento

#necessário importar o estado agente para a alteração para voltar ao estado inicial
#Pois os objetivos são estados
from agente.controlo_delib.modelo.estado_agente import EstadoAgente

class MecDelib:
    """"classe Mecanismo de Deliberação"""

    #O mecanismo de deliberação atua sobre um raciocinio sobre os fins ao que é chamado de deliberação pois produz um conjunto de objetivos
    #O planeamento / raciocinio sobre os meios é feito externamente e depois é injetado no controlo deliberativo
    def __init__(self, modelo_mundo):
        self.__modelo_mundo = modelo_mundo

        #alteração para que o agente volte à posição inicial
        self.__posicao_inicial = None #atributo privado que guarda a posição inicial do agente

        

    #A alteração para o agente volte à posição inicial  
    # Foi feito desta forma para garantir que volta á posicao inicial de forma simples e clara
    #Assim não é oreciso alterar o planeador nem adicionar metodos muito complexos
    #Ao alterar diretamente o mecanismo de deliberação estamos a garantir que esta funcionalidade funciona para qualquer ambiente e tanto para o agente deliberativo como o agente delib_pdm
    #Desta forma evitamos dependencias desnecessárias entre modulos
    def deliberar(self):
        """retorna lista de estados"""
        #O deliberar define o que fazer com base nas percepções do mundo
    
        #No inicio da deliberação guarda a posição inicial
        if self.__posicao_inicial is None: #verificamos se existe uma posicao inicial
            estado_atual = self.__modelo_mundo.obter_estado() #variavel auxiliar que guarda o estado atual para melhorar a legibilidade do codigo
            self.__posicao_inicial = estado_atual.posicao #cada estado tem o seu atributo posicao, esta é guardada no atributo posicao_inicial

        #gerar os objetivos        
        objetivos  = self.__gerar_objetivos()
        #se houver objetivos, então retornamos o resultado da seleção desses objetivos
        if objetivos:
            return self.__selecionar_objetivos(objetivos)
        
        #apenas entra no bloco abaixo se nao hover mais alvos pois o gerar objetivos vai retornar uma lista vazia, ou seja false
        # Se não houver mais alvos, voltar à posição inicial
        if self.__posicao_inicial is not None:
            return [EstadoAgente(self.__posicao_inicial)] #Instancia se um EstadoAgente pois os objetivos são estados, e o metodo deliberar retorna um conjunto de de objetivos
        #Então nesta secção retorna se uma lista com um estado agente com a posicao inical, ou seja o objetivo final será a posição aonde o agente começou



    def __gerar_objetivos(self):
        #define os objetivos do agente
        #para isso usamos um gerador python        
        objetivos = [estado for estado in self.__modelo_mundo.obter_estados() 
                if self.__modelo_mundo.obter_elemento(estado) == Elemento.ALVO]
        #print(f"Objetivos: {objetivos}")
        #print(f"self.__modelo_mundo.obter_estados(): {self.__modelo_mundo.obter_estados()}")
        #print(f"self.__modelo_mundo.obter_elemento(estado): {self.__modelo_mundo.obter_elemento(estado)}")
        return objetivos
        #return [estado for estado in self.__modelo_mundo.obter_estados() 
        #        if self.__modelo_mundo.obter_elemento(estado) == Elemento.ALVO]
    
    def __selecionar_objetivos(self, objetivos):
        #recebe uma lista de objetivos
        #temos que filtrar os objetivos por distancia
        #o metodo distancia é passado como um objeto
        objetivos.sort(key=self.__modelo_mundo.distancia)
        return objetivos #retorna os objetivos ordenados por distancia

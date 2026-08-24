from lib.mod.estado import Estado

class EstadoAgente(Estado):
    """" estado do agente herda de estado do package mod"""
    #estado que mantem informação de posição
    #guarda no construtur a posiçao interna

    def __init__(self,posicao):
        self.__posicao = posicao #é um tuplo
    
    @property
    def posicao(self):
        return self.__posicao #propriedade read only, não tem setter
    
    def id_valor(self):
        #retorna um identificador unico para o estado
        return hash(self.__posicao)

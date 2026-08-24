from ecr.estimulo import Estimulo 
from sae.ambiente.elemento import Elemento

#EstimuloAlvos é uma especialização de Estimulo
#EstimuloAlvo é um estimulo que detecta a presença de um alvo na direção indicada
#Ao herdar Estimulo, está a ser promovida uma reutilização de codigo o que ajuda na organização do projeto
class EstimuloAlvo(Estimulo):
    def __init__(self,direcao, gama = 0.9):
        #Os atributos direccao e gama são privados, por isso começam com __
        #garantindo assim que sejam acessados apenas dentro da classe, o que garnate o encapsulamento
        #e projege os dados de acesso externo, o que pode ser um problema de segurança e aumenta a complexidade do código
        self.__direccao = direcao
        self.__gama = gama

    def detectar(self, percepcao):
        #percepcao é um dicionario que contém a informações do ambiente que o agente está a observar
        #o _ é utilizado para ignorar o terceiro elemento do tuplo
        #è extraido os valor de elemento e distancia na direcção indicada
        (elemento, distancia, _) = percepcao[self.__direccao]
        #Se o elemento for um alvo, então é retornada a intensidade do estimulo
        #A intensidade é calculada com: gama^distancia, caso o elemento seja um alvo, caso contrário é 0
        intensidade = self.__gama**distancia if elemento == Elemento.ALVO else 0
        return intensidade




    
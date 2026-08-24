from ecr.estimulo import Estimulo

# EstimuloObst é uma especialização de Estimulo, o que ajuda na reutilização de código, melhorando a organização do projeto
# EstimuloObst é um estimulo que detecta a presença de um obstáculo na direção indicada
class EstimuloObst(Estimulo):
    #Construtor da classe EstimuloObst, recebe a direção e a intensidade do estimulo
    #São atributos privados, por isso começam com __, fazendo assim que sejam acessados apenas dentro da classe
    #O que garante o encapsulamento e protege os dados de acesso externo, o que pode ser um problema de segurança e aumenta a complexidade do código
    def __init__(self,direccao, intensidade = 1):
        self.__direccao = direccao
        self.__intensidade = intensidade
    
    def detectar(self, percepcao):
        #contacto_obst retorna True se houver contacto com obstáculo
        if percepcao.contacto_obst(self.__direccao):
            return self.__intensidade
        else:
            return 0

   
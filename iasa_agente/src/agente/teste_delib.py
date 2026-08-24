
#Para evitar problemas imports, as classes devem sempre ser importadas sempre da mesma forma para não causar problema
#Porque o python identifica os modulos pelo seu caminho e não pelo ficheiro em si.
#Ao importar classes com caminhos diferentes está se a criar versões paralelas das classes
# Isso causa problemas pois as comparações entre essas versões falham de forma silenciosa o que torna muito dificil de identificar o erro
#Dai ser muito importante ser consistente na forma em como se importa as classes para os diferentes modulos


from sae.ambiente.ambiente import Ambiente
from sae.agente.transdutor import Transdutor
from sae.defamb import DEF_AMB

from agente.controlo_delib.modelo.modelo_mundo import ModeloMundo
from agente.controlo_delib.modelo.estado_agente import EstadoAgente
from agente.controlo_delib.mec_delib import MecDelib
from lib.plan.plan_pee.planeador_pee import PlaneadorPEE

#Este módulo é otilizado para testar os diversos componentes do agente deliberativo
#Antes de avançar para a implentação do mesmo

#metodo que obtem uma perceção
def obter_percepcao():
    num_amb = 4 #numero do ambiente que vai ser utilizado (labirinto)
    ambiente = Ambiente(DEF_AMB[num_amb]) #inicia o ambiente com o labirinto definido no modulo defamb da bibliotica sae
    transdutor = Transdutor() #inicializa o transdutor
    transdutor.iniciar(ambiente) #inicia o transdutor com o ambiente
    return transdutor.percepcionar() #retorna uma percepção


#metodo que atualiza o modelo do mundo
def actualizar_modelo_mundo():

    #Os testes abaixo (doctests) são executados quando o modulo é executado
    #Para realizar um doctest, é necessário colocar dentro de uma docstring a string '>>> '
    #e o teste vai:
    #executar o codido após o >>>
    #comparar o resultado com o que está na linha seguinte
    #reportar caso haja alguma diferença

    #Sendo que o doctest compara o resultado com a string seguinte 
    #então é importante que o resultado seja exatamente igual,
    #deve se ter atenção a whitspaces pois estes podem causar falhas nos testes
    """
    Teste de atualização do modelo do mundo
    

    >>> modelo_mundo = actualizar_modelo_mundo()
    >>> modelo_mundo.alterado
    True

    >>> estado = modelo_mundo.obter_estado()
    >>> estado.posicao
    (0, 0)

    >>> estados = modelo_mundo.obter_estados()
    >>> len(estados)
    671

    >>> operadores = modelo_mundo.obter_operadores()
    >>> len(operadores)
    4

    >>> estado = EstadoAgente((28,9))
    >>> modelo_mundo.obter_elemento(estado)
    <Elemento.ALVO: 'A'>
    """
    percepcao = obter_percepcao() #guarda a percepcao com o metodo obter percepcao defenido acima
    modelo_mundo = ModeloMundo() #inicializa o modelo do mundo
    modelo_mundo.actualizar(percepcao) #atualiza o modelo do mundo com a percepcao guardada
    return modelo_mundo #retorna o modelo do mundo


#metodo que gera os objetivos
def gerar_objetivos():
    #Testes sobre o modulo do MecDelib
    """
    >>> objetivos = gerar_objetivos()
    >>> len(objetivos)
    3
    """
    modelo_mundo = actualizar_modelo_mundo() #atualiza o modelo do mundo com o metodo defenido acima
    mec_delib = MecDelib(modelo_mundo) #inicializa o mecanismo deliberativo com o modelo do mundo atualizado
    return mec_delib.deliberar() #delibera sobre o mecanismo deliberativo e retorna os objetivos gerados


#metodo que gera um plano
def gerar_plano():
    #Testes sobre o modulo do planeadorPEE
    """
    >>> plano = gerar_plano()
    >>> plano.dimensao
    37
    """
    #Uma grande vantagem de fazer testes unitários é que podemos testar o código de forma isolada
    #E sempre que fazemos outro teste os testes anteriores continuam a ser verificados
    #O que impede que ao resolver um problema se introduza outro erro
    planeador = PlaneadorPEE() #guarda um planeador com uma instancia de planeadorPEE (Procura em Espaço de Estados)
    modelo_mundo = actualizar_modelo_mundo() #guarda o modelo do mundo atualizado
    objetivos = gerar_objetivos() #guarda os objetivos com o metodo defenido acima
    return planeador.planear(modelo_mundo, objetivos) #sobre o planeador, faz planear passando o modelo do mundo e os objetivos

# Executar teste
#Apenas corre se o script for executado diretamente
if __name__ == "__main__":
    import doctest
    doctest.testmod()


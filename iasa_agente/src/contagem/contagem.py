from modelo.problema_contagem import ProblemaContagem
from modelo.heuristica_contagem import HeuristicaContagem
from lib.pee.prof.procura_profundidade import ProcuraProfundidade
from lib.pee.prof.procura_prof_lim import ProcuraProfLim
from lib.pee.prof.procura_prof_iter import ProcuraProfIter
from lib.pee.larg.procura_largura import ProcuraLargura
from lib.pee.melhor_prim.procura_custo_unif import ProcuraCustoUnif
from lib.pee.melhor_prim.procura_sof import ProcuraSof
from lib.pee.melhor_prim.procura_aa import ProcuraAA
from lib.pee.mec_proc.no import No

"""
Para o processo de raciocínio automático envolve duas atividades principais:
Uma é a exploração das opções, que implica um raciocínio prospectivo 
e uma simulação interna com base no problema q se quer resolver
Outra é a avaliação de opções na medida dos recursos q são necessários
e do valor (utilidade) que se tem por seguir essa determinada opção
"""

"""
A representação de um problema implica um:
Estado - situação do problema
Operador - ação que produz uma transição de estado
"""

"""
No caso geral o raciocínio automático
temos um estado atual, vemos se é objetivo, se não,
 produzimos uma simulação de outros estados(estados sucessores)
 até encontrar um que seja objetivo, se não houver,
 então para todos os estados sucessores temos de gerar outros estados sucessores 
 até encontrar um estado que seja objetivo
"""

#Problema Concreto: a partir do valor inicial, alcançar o valor final a partir do conjunto de incrementos
VALOR_INICIAL = 0
VALOR_FINAL = 9
#INCREMENTOS = [5, 1, 8, 2, 7]
INCREMENTOS = [1,2,-1]

problema  = ProblemaContagem(VALOR_INICIAL, VALOR_FINAL, INCREMENTOS)
#mec_proc = ProcuraProfundidade() #procura em profundidade - não é otima nem completa, mas tem boa memoria
"""
OUTPUT:
Dimensão:3
Custo:147
Passos:
Estado:0
Operador:7
Estado:7
Operador:7
Estado:14
Operador:7
Nós processados:16
Nós em memória:16
Nós eliminados:0
"""
#mec_proc = ProcuraLargura() #procura em largura - é otima e completa, mas tem má memoria
# o nr de nos em memoria é igual ao numero de nós processados pois os nos sucessores tem uma referencia para o antecessor em toda a arvore de procura
#logo todos os nós que são processados estão em memoria
"""
OUTPUT:
Dimensão:3
Custo:153
Passos:
Estado:0
Operador:5
Estado:5
Operador:8
Estado:13
Operador:8
Nós processados:216
Nós em memória:216
"""

#Alternativas mais eficientes do que a procura em profundidade e em largura:

#mec_proc = ProcuraProfLim() #limita a profundidade
#devido a haver a nariavel nó que mantem sempre um no em processamento, logo há sempre mais um nó na contagem
# esse nó apenas é eleminado no fim do ciclo
#Complexidade expacial = O(b^d) + 1

"""
OUTPUT:
Dimensão:3
Custo:147
Passos:
Estado:0
Operador:7
Estado:7
Operador:7
Estado:14
Operador:7
Nós processados:16

"""
#mec_proc = ProcuraProfIter() #utiliza a profundidade iterativa com limites de profundidade crescentes

"""
OUTPUT:
Custo:147
Passos:
Estado:0
Operador:7
Estado:7
Operador:7
Estado:14
Operador:7
Nós processados:16

"""
#mec_proc = ProcuraCustoUnif()
#è uma procura em grafo, que elemina os nós repetidos, logo a solução está optimizada na medidada do custo
"""
OUTPUT:
Dimensão:20
Custo:20
Passos:
Estado:0
Operador:1
Estado:1
Operador:1
Estado:2
Operador:1
Estado:3
Operador:1
Estado:4
Operador:1
Estado:5
Operador:1
Estado:6
Operador:1
Estado:7
Operador:1
Estado:8
Operador:1
Estado:9
Operador:1
Estado:10
Operador:1
Estado:11
Operador:1
Estado:12
Operador:1
Estado:13
Operador:1
Estado:14
Operador:1
Estado:15
Operador:1
Estado:16
Operador:1
Estado:17
Operador:1
Estado:18
Operador:1
Estado:19
Operador:1
Nós processados:186

"""

#Os metodos abaixo necessitão uma solução com heuristica
#mec_proc = ProcuraSof()
#o custo aumenta significativamente pois ele está alinhada ao objetivo, aproxima se o mais rapidamente possivel do objetivo sacrificando o custo
"""
OUTPUT:
Dimensão:3
Custo:153
Passos:
Estado:0
Operador:8
Estado:8
Operador:8
Estado:16
Operador:5
Nós processados:16

"""
# mec_proc =ProcuraAA()
#Procura optima em todas as prespectivas, é completo, e tem a menor complexidade computacional
"""
OUTPUT:
Dimensão:20
Custo:20
Passos:
Estado:0
Operador:1
Estado:1
Operador:1
Estado:2
Operador:1
Estado:3
Operador:1
Estado:4
Operador:1
Estado:5
Operador:1
Estado:6
Operador:1
Estado:7
Operador:1
Estado:8
Operador:1
Estado:9
Operador:1
Estado:10
Operador:1
Estado:11
Operador:1
Estado:12
Operador:1
Estado:13
Operador:1
Estado:14
Operador:1
Estado:15
Operador:1
Estado:16
Operador:1
Estado:17
Operador:1
Estado:18
Operador:1
Estado:19
Operador:1
Nós processados:101

"""


mecanismos_a_testar = [
    # ("Procura em Profundidade", ProcuraProfundidade(), False), # Comentado porque fica preso num ramo infinito com o incremento -1!
    ("Procura em Largura", ProcuraLargura(), False),
    ("Procura em Profundidade Limitada", ProcuraProfLim(), False),
    ("Procura em Profundidade Iterativa", ProcuraProfIter(), False),
    ("Procura de Custo Uniforme", ProcuraCustoUnif(), False),
    ("Procura Sôfrega", ProcuraSof(), True),
    ("Procura A*", ProcuraAA(), True)
]

for nome, mec_proc, usa_heuristica in mecanismos_a_testar:
    print(f"\n{'='*50}")
    print(f" A EXECUTAR: {nome}")
    print(f"{'='*50}")
    
    if usa_heuristica:
        solucao = mec_proc.procurar(problema, HeuristicaContagem(VALOR_FINAL))
    else:
        solucao = mec_proc.procurar(problema)

    #Print das informações da solução
    if solucao:
        #representação do nos criados e eliminados
        print(f"Dimensão:{solucao.dimensao}")
        print(f"Custo:{solucao.custo}")
        print(f"Passos:")

        #solucao é iteravel
        for passo in solucao:
            print(f"Estado:{passo.estado.valor}")
            print(f"Operador:{passo.operador.incremento}")

        print(f"Nós processados:{mec_proc.nos_processados}")
        print(f"Maximo numero de nós em memória:{mec_proc.nos_em_memoria}")
        
        #Para mostrar o numero de nós repetidos foi adicionado o atributo estados repetidos na classe procura grafo
        #funciona apenas para a classes de procura melhor primeiro pois e«herdam procura grafo logo o atributo é visivel
        if hasattr(mec_proc, '_estados_repetidos'):
            print(f"Estados repetidos: {mec_proc._estados_repetidos}")
    else:
        print("Nenhuma solução encontrada.")

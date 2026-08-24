#import sys

#print("_________________________")
#print(sys.path)
#print("_________________________")

#from iasa_agente.src.agente.agente_delib_pdm import AgenteDelibPDM
from agente.agente_delib_pdm import AgenteDelibPDM
from sae import Simulador
from agente.agente_react import AgenteReact
from agente.agente_delib import AgenteDelib

if __name__ == "__main__":       
    #Teste de uso de agente reactivo, ainda esta muito simplificado
    #agente = AgenteReact()
    #agente = AgenteDelib()
    #O Agente ainda ignora obstaculos e alvos, apenas explora aleatóriamente
    #A instancia do agente é passada para o simulador
    #simulador = Simulador(1, agente)
    #simulador = Simulador(4, agente, vista_modelo=True)
    agente = AgenteDelibPDM()
    simulador = Simulador(4, agente, vista_modelo=True)

    simulador.executar()
# Inteligência Artificial para Sistemas Autónomos (IASA)

Este repositório contém os projetos desenvolvidos no âmbito da disciplina de Inteligência Artificial para Sistemas Autónomos (IASA). O objetivo central destes projetos é a exploração, conceptualização e implementação de diversas arquiteturas para **Agentes Autónomos Inteligentes**.

O trabalho encontra-se dividido em componentes construídos em **Java** e **Python**, abrangendo desde o paradigma comportamental (agentes reativos) até ao paradigma simbólico (agentes deliberativos com planeamento e processos de decisão de Markov).

---

## 📸 Demonstrações

*(Nota: Os vídeos completos encontram-se na pasta `preview`)*

### 1. Agente Deliberativo (PDM) num Labirinto
Neste exemplo, o agente analisa a utilidade de cada estado no ambiente para maximizar a sua recompensa futura lidando com incertezas.
> **Ver vídeo:** [`vidDemoSimulador4agenteDelibPDM.mp4`](./preview/vidDemoSimulador4agenteDelibPDM.mp4)

### 2. Algoritmos de Procura em Espaço de Estados (Problema da Contagem)
Demonstração de execução e métricas de desempenho de algoritmos clássicos de IA: *Profundidade*, *Largura*, *Custo Uniforme*, *Sôfrega (Greedy)* e *A**.
> **Ver vídeo:** [`demoOutputProblemaContagemMecanismosProcura.mp4`](./preview/demoOutputProblemaContagemMecanismosProcura.mp4)

---

## 🏗️ Estrutura do Projeto

O projeto está dividido em duas partes principais:

### `iasa_jogo` (Parte 1 - Java)
Representa a infraestrutura base e conceptual do projeto, aplicando os conceitos de modularização, abstração e modelação UML para um Agente Reativo.
* Implementação orientada a objetos (interfaces, herança, coesão/acoplamento).
* Máquina de estados controlada por input de consola (Eventos: SILÊNCIO, RUIDO, ANIMAL, FUGA).

### `iasa_agente` (Partes 2, 3 e 4 - Python)
Implementação de simuladores visuais de complexidade crescente:
* **Agentes Reativos:** Baseados no paradigma estímulo-resposta. Reagem instintivamente ao ambiente.
* **Planeamento (Procura em Espaço de Estados - PEE):** Formulação de planos de ação (A*) definindo um caminho entre o estado inicial e um objetivo (Problema da Contagem).
* **Processos de Decisão de Markov (PDM):** Cálculo de políticas de decisão e utilidades em ambientes com graus de incerteza usando o algoritmo de Bellman.

---

## 🚀 Como Correr (How to Run)

Para correres este projeto na tua máquina local, certifica-te que tens o **Java** e o **Python 3** instalados.

### 1. Correr o Simulador em Java (Terminal)
Entra na pasta `iasa_jogo/src` e compila o código fonte, de seguida executa a classe principal:

```bash
cd iasa_jogo/src
javac jogo/Jogo.java
java jogo.Jogo
```
*O programa irá pedir um "Evento". Escreve `s` (silêncio), `r` (ruído), `a` (animal), `f` (fuga) ou `t` (terminar) e dá Enter para veres a máquina de estados reagir.*

### 2. Correr o Simulador em Python (Agentes Visuais)

Para os scripts Python funcionarem, é fundamental garantires que a raiz do código (`src`) e as bibliotecas (`src/lib`) estão incluídas no **PYTHONPATH**.

Se usares o terminal do VSCode ou PowerShell:
```powershell
cd iasa_agente
$env:PYTHONPATH="src;src/lib"
python src/teste.py
```
*(No terminal de Linux/Mac usa: `export PYTHONPATH="src:src/lib"`)*

No ficheiro `teste.py` podes alterar se pretendes simular o `AgenteReact`, `AgenteDelib` ou `AgenteDelibPDM`, assim como o tipo de ambiente simulado.

### 3. Correr o Teste de Algoritmos de Procura
Para testares e comparares a eficiência (complexidade de tempo/espaço) dos vários algoritmos implementados (A*, Largura, Profundidade, etc.):

```powershell
cd iasa_agente
$env:PYTHONPATH="src;src/lib"
python src/contagem/contagem.py
```

---

## 📚 Documentação
Toda a documentação académica, contendo a síntese de conceitos teóricos de IA, métricas de avaliação dos algoritmos e diagramas UML detalhados da arquitetura, encontra-se disponível no relatório oficial em [`academic_documentation/Relatório_IASA_51827.pdf`](./academic_documentation/Relatório_IASA_51827.pdf).

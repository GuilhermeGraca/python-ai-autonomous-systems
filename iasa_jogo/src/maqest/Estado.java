package maqest;

import java.util.Map;
import java.util.HashMap;

import agente.Accao;
import maqest.Transicao;
import ambiente.Evento;
import jogo.ambiente.EventoJogo;

/*
 * Os vários estados de um sistema e a forma como este evoluem ao longo do tempo constituem a dinâmica de um sistema 
 * O comportamento de um sistama corresponde à forma como este age (gera informação à saida dependendo da informação de recebe à entrada)
 * O comportamento de um sistama corresponde à forma como este age (gera informação à saida dependendo da informação de recebe à entrada)
 * 
 * Num modelo formal de computação existem conjuntos de simbolos que se chamãm de alfabeto.
 * Existe um alfabeto de entrada (simbolo de somatório E) e um alfabeto de saida (Z)
 * O conjunto de estados possiveis é designado por Q
 * Existem 
 * funções de saida: gama: Q*E -> Z (Máquinas de Mealy - depende das entradas) ou gama: Q -> Z (Máquina de Moore - não depende das entradas)
 * funções de transição de estado: delta: Q*E -> Q
 * 
 */

public class Estado {
    //alteração feita na aula, o atributo nome da classe Estado foi alterado para readonly
    private String nome;

    //pois no UML que são 0 ou mais transições
    private Map<Evento, Transicao> transicoes;



    public Estado(String nome) {
        this.nome = nome;
        //Hash map é uma tabela indexada por chaves
        transicoes = new HashMap<Evento, Transicao>();
    }

    //metodo getter por o atributo nome é readonly
    public String getNome() {
        return nome;
    }

    public Transicao processar(Evento evento) {
        return transicoes.get(evento);
    }


    //Dois metodos com o mesmo nome mas com assinaturas diferentes
    //O metodo dá return da instacia que esta a executar o metodo 
    public Estado transicao(Evento evento, Estado estadoSucessor) {
        transicoes.put(evento, new Transicao(estadoSucessor, null));
        return this;
    }

    public Estado transicao(Evento evento, Estado estadoSucessor, Accao accao){
        transicoes.put(evento, new Transicao(estadoSucessor, accao));
        return this;
    }


    
}

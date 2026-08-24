package jogo;

import jogo.ambiente.AmbienteJogo;
import jogo.ambiente.EventoJogo;
import jogo.personagem.Personagem;

/*
 * O codigo funcional deste projeto está indicados nos powerpoints P1-iasa-proj
 * através de modelos de interação com diagramas de sequencia
 * 
 * Os diagramas de sequencia  descrevem a comunicação entre as partes do  sistema com um foco na sequencia temporal de interação
 * Os diagramas de sequencias são caracterizados por terem:
 * Uma organização bidimensional: Em que a estrutura e representada na horizontal e o tempo e representado na vertical
 * Elementos de modelação: O diagrama é constituido por uma lifeline que representa o tempo de execução,´
 * um foco de activação que representa a execusão de operações, Mensagem e operador que é um fragmento de interação com uma semântica especifica (ex: loop)
 * 
 * Existem varios tipos de operadores:
 * (apenas estão explicadas as que não têm nomes auto explicativos)
 * ref(referência a fragmento de código), loop, break, alt(seleção de fragmento de interação),
 *  par(regiões paralelas), assert(fragmento de interação e requerido), opt(opcional), neg, region(não são permitidas outras mensagens)
 */

public class Jogo {
    //No UML o que está sublinhado é static

    //atributos privados para reduzir o acoplamento e aumentar o encapsulamento
    //no UML está indicado que existe uma composição de Personagem em Jogo com o nome personagem
    private static Personagem personagem; // alta coesao - a Personagem realiza funções específicas de personagem
    //no UML está indicado que existe uma composição de AmbienteJogo em Jogo com o nome ambiente
    private static AmbienteJogo ambiente;  

    //o metodo executar é pricvado e é chamdo dentro do main
    public static void main(String[] args) {
        ambiente = new AmbienteJogo();
        personagem = new Personagem(ambiente);
        executar();
    }

    // método privado para encapsular a lógica de execução do jogo
    private static void executar() {
        //este codigo corresponde ao operador loop apresentado na pg9 do P1-iasa-proj.pdf
        //o loop não é expecificado no UML qual é o tipo de loop, mas pela indicação da expressão booleana 
        //e o contexto do jogo então o ciclo indicado é o: do while
        do {             
            ambiente.evoluir();
            personagem.executar();
        } while (ambiente.getEvento() != EventoJogo.TERMINAR);
        
    
    }
}

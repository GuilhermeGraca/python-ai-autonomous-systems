package jogo.personagem;

import agente.Accao;
import agente.Controlo;
import agente.Percepcao;
import ambiente.Evento;
import jogo.ambiente.ComandoJogo;
import jogo.ambiente.EventoJogo;
import maqest.Estado;
import maqest.MaquinaEstados;

/*
 * Na realização de grandes projetos um dos objetivos principais é reduzir a complexidade desorganizada e controlar a complexidade organizada
 * necessária para a realização do projeto. Para escolher a melhor solução para um problema, geralmente a melhor é sempre a mais simples
 * 
 * Na arquitetura de sistemas, existem alguma métricas que ajudam a avaliar a qualidade do sistema, como:
 * Acoplamento - indica o grau de independencia entre modulos
 * Coesão - indica o nivel de coereência entre os modulos, ou seja até que ponto o modulo é focado em uma unica tarefa; Geralmente é dito que no desenvolvento de código, cada função deve apenas ter uma unica responsabilidade
 * Simplicidade - facilidade de compreenção
 * Adaptabilidade - nivel de facilidade de alteração, de modo a implementar novas alterações nos sistemas
 * 
 * Acoplamento:
 * No uso de realações entre classes, existem alguns tipos de relação que têm menor nivel de acoplamento, como a dependencia, 
 * e outras que têm um maior nivel de acoplamento como a herança
 * 
 * Ao aumentar o nivel de acoplamento, estamos a diminuir a coesão do projeto, logo ao produzir uma arquitetura de software devem ser feitas escolhas de modo a gerir a complexidade
 * 
 * Modolarização:
 * Existem diverças formas de modolarizar um sitema, pode se:
 * fazer uma decomposição em partes coesas, fazer uma factorização do codigo de forma a eleminar redundancias
 * Pode se tambem fazer o encapsulamento, que consiste mem isolar as partes internas do sistema dem relação ao exterior, por exemplo ao reduzir interações e com o uso de interfaces
 * 
 */

//O uso de implements garante um alto nivel de acomplamento reduzindo o nivel de complexidade desorganizada
//Ao aumentar o nivel de acoplamente tambem é reduzido o nivel de coesão, por isso é necessário haver uma gestão da complexidade 
public class ControloPersonagem implements Controlo {
    //atributo que faz o contro de estados
    private MaquinaEstados maqest;

    public ControloPersonagem() {
        //Dinamina da personagem defenida na pg.13

        //O Conjunto de estados Q caracterizão a personagem
        //Q = {Procura,Inspecção,Observação,Registo}
        Estado procura = new Estado("Procura");
        Estado inspeccao = new Estado("Inspeccao");
        Estado observacao = new Estado("Observacao");
        Estado registo = new Estado("Registo");

        //As ações fazem parte do alfabeto de saida Z da maquina de estados
        //Z = {Procurar, Aproximar, Observar }
        Accao procurar = new Accao(ComandoJogo.PROCURAR);
        Accao aproximar = new Accao(ComandoJogo.APROXIMAR);
        Accao observar = new Accao(ComandoJogo.OBSERVAR);
        Accao fotografar = new Accao(ComandoJogo.FOTOGRAFAR);

        procura
            .transicao(EventoJogo.ANIMAL, observacao, aproximar)
            .transicao(EventoJogo.RUIDO, inspeccao, aproximar)
            .transicao(EventoJogo.SILENCIO, procura, procurar);

        inspeccao
            .transicao(EventoJogo.ANIMAL, observacao, aproximar)
            .transicao(EventoJogo.RUIDO, inspeccao, procurar)
            .transicao(EventoJogo.SILENCIO, procura);

        observacao
            .transicao(EventoJogo.ANIMAL, registo, observar)
            .transicao(EventoJogo.FUGA, inspeccao);

        registo
            .transicao(EventoJogo.FOTOGRAFIA, procura)
            .transicao(EventoJogo.FUGA, procura)
            .transicao(EventoJogo.ANIMAL, registo, fotografar);

        maqest = new MaquinaEstados(procura);//estado inicial
    }

    @Override
    public Accao processar(Percepcao percepcao) {
        //Subsistema de controlo
        Evento evento = percepcao.getEvento();
        Accao accao = maqest.processar(evento);
        mostrar();
        return accao;
    }

    //metodo auxiliar, mantem a simplicidade e coesão
    private void mostrar() {
        System.out.printf("\nEstado: %s\n", getEstado().getNome());
    }

    //Há aqui uma delegação de proceçãmento, porque o estado da personagem é o estado da maquina de estados
    public Estado getEstado() {
        return maqest.getEstado();
    }

    
}

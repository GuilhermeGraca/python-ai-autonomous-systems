package jogo.ambiente;

import ambiente.Ambiente;
import ambiente.Comando;
import ambiente.Evento;
import java.util.HashMap;
import java.util.Map;
import java.util.Scanner;


/*
 * Esta classe tem dependencia da interface Ambiente
 * 
 */
public class AmbienteJogo implements Ambiente {
    
    private Evento evento;

    private Scanner scanner = new Scanner(System.in);

    private Map<String, EventoJogo> eventos;


    //Inicializa o mapeamento de codigos de eventos correspondendo os aos eventos
    public AmbienteJogo() {
        //programação mais simples emais clara do que utilizar um if else
        //definição declarativa
        //Os eventos fazem parte do alfabeto de Entrada E
        //E = {SILENCIO,RUIDO,ANIMAL,FUGA, TERMINAR}
        eventos = new HashMap<String, EventoJogo>();
        eventos.put("s", EventoJogo.SILENCIO);
        eventos.put("r", EventoJogo.RUIDO);
        eventos.put("a", EventoJogo.ANIMAL);
        eventos.put("f", EventoJogo.FUGA);  
        eventos.put("t", EventoJogo.TERMINAR);
    }

    @Override
    public void evoluir() {
        //evolui um evento
        evento = gerarEvento();
    }


    //se for diferente de nulo mostra o, independentemente disso, retorna o evento
    @Override
    public Evento observar() {
        if (evento != null) {
            evento.mostrar();
        }
        return evento;
    }
    
    //mostra o comando no ecrã
    @Override
    public void executar(Comando comando) {
        comando.mostrar();
    }

    //gera um novo evento com base no input do utilizador
    private EventoJogo gerarEvento() {
        System.out.print("\nEvento= ");
        String codigoEvento = scanner.next();
        return eventos.get(codigoEvento);
    }

    //read only
    public Evento getEvento(){
        return evento;
    }
}

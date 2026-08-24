package jogo.ambiente;

import ambiente.Evento;

//O uso de implements garante um alto nivel de acomplamento reduzindo o nivel de complexidade desorganizada
public enum EventoJogo implements Evento {
    SILENCIO, RUIDO, ANIMAL, FUGA, FOTOGRAFIA, TERMINAR;

    //mostra o evento no ecrã
    @Override
    public void mostrar() {
        System.out.printf("\nEvento: %s\n", this);
    }

}



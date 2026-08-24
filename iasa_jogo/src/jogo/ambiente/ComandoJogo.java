package jogo.ambiente;

import ambiente.Comando;


//O uso de implements garante um alto nivel de acomplamento reduzindo o nivel de complexidade desorganizada
public enum ComandoJogo implements Comando {
    PROCURAR, APROXIMAR, OBSERVAR, FOTOGRAFAR;

    //mostra o comando no ecrã
    @Override
    public void mostrar() {
        System.out.printf("\nAcção: %s\n", this);
    }
    
}

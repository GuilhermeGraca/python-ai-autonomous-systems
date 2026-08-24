package maqest;

import agente.Accao;


public class Transicao {
    //read only
    private Accao accao;
    private Estado estadoSucessor;

    
    public Transicao(Estado estadoSucessor, Accao accao) {
        this.estadoSucessor = estadoSucessor;
        this.accao = accao;
    }

    public Accao getAccao() {
        return accao;
    }  
    
    public Estado getEstadoSucessor() {
        return estadoSucessor;
    }
}

package maqest;

import agente.Accao;
import ambiente.Evento;


public class MaquinaEstados {
    private Estado estado;

    public MaquinaEstados(Estado estadoInicial) {
        this.estado = estadoInicial;
    }

    public Accao processar(Evento evento){
        //Subsistema da maquina de estados
        //Processamento tal como descrito no diagrama da pg.12
        Transicao transicao = estado.processar(evento);
        if(transicao != null){
            estado = transicao.getEstadoSucessor();
            return transicao.getAccao();
        }else{
            return null;
        }
    }

    //É read only
    public Estado getEstado() {
        return estado;
    }
}

package agente;

import ambiente.Evento;

public class Percepcao{
    //Há indicação no UML de que o atrabuto evento é read only, logo é necessãrio implementar
    //Um metodo getter
    private Evento evento;

    //metodo publico +
    public Evento getEvento(){
        return evento;
    }

    //metodo publico +
    public Percepcao(Evento evento){
        this.evento = evento;
    }


}
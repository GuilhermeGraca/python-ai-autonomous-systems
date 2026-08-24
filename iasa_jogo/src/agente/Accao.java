package agente;

import ambiente.Comando;

public class Accao{
    //Há indicação no UML de que o atributo comando é read only, logo é necessãrio implementar
    //um metodo getter
    //atributo privado
    private Comando comando;

    //metodo publico+
    public Comando getComando(){
        return comando;
    }
    //metodo publico+
    public Accao(Comando comando){
        this.comando = comando;
    }
}
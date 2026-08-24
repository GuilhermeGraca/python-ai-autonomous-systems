package jogo.personagem;


import agente.Agente;
import jogo.ambiente.AmbienteJogo;


//A classe Personagem extende a classe Agente pos no UML está indicado uma generalização de Personagem em Agente
//O uso de extends garante um alto nivel de acomplamento reduzindo o nivel de complexidade desorganizada
public class Personagem extends Agente{


   // O construtor da classe Personagem recebe um AmbienteJogo como argumento
    public Personagem(AmbienteJogo ambiente){
        //no uml está apenas indicado que o construtor recebe apenas ambiente, mas como a classe Agente tem um construtor que recebe um ambiente e um controlo, 
        //então é chamado o  super da classe Agente com o ambiente recebido no parametro do construtor da Personagem e um novo ControloPersonagem (new ControloPersonagem())
        super(ambiente, new ControloPersonagem());
        //há uma alta coesão pois a função construtura tem apenas uma função especifica

    }
}

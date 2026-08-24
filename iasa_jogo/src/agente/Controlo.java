package agente;

//Uma interface define um contrato de prestação de servições independente da implementação
//Ou seja ao utilizar a interface Controlo, todos os metodos aqui definidos têm de ser implementados

//No UML um circulo vazio indica uma interface

//A interface controlo é uma composição da classe agente, pois é utilizada em um dos seus metodos
public interface Controlo{
    //publico +
    public Accao processar(Percepcao percepcao);
}
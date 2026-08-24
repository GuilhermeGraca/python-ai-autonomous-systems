package agente;

import ambiente.Ambiente;
import ambiente.Evento;

/*
 * Informações aprendidas pelos slides do powerpoint 03-introd-eng-software
 * Um fundamento muito importante para os diagramas um são a forma de como as relações entre as classes são representadas
 * 
 * As relações entre classes podem ser:
 * Dependencias (linha tracejada com seta não preenchida) - uma parte utiliza outra parte, por ex, um parametro de um metodo tem uma instancia de outra classe
 * Associações (linha continua com seta não preenchida) - um parte é estruturalmente associada a outra parte, por ex, um atributo é parte de outra classe
 * Agregações (linha continua  com losango não preenchido) - uma parte é parte de um todo, por ex, relação entre carro e volante,
 * o tempo de existencia do volante é independente do carro, o volante pode existir sem o carro
 * Composições (linha continua com losango preenchido) - uma parte é parte de um todo mas não pode existir sem o todo, por ex, casa e divisões, as divisões não existem sem a casa, 
 * o tempo de existencia das divisões é o mesmo da casa.
 * Generalizações (linha continua com triangulo não preenchido) - uma classe é uma generalização de outra classe, por ex, um carro é um veiculo, normalmente indica herança
 * 
 * As relações entre classes tem algumas propriedades, como:
 * Direcção - indica a direcção do fluxo de informação
 * Multiplicidade - indica o numero de instancias que podem estar associadas a uma instancia de outra classe
 * Papel - indica o papel que uma classe tem em uma relação
 * Qualificação - designa uma chave utilizada para obter um item da coleção
 * 
 */

//No UML, como o nome da classe está em itálico então indica que agente é uma classe abstrata
//Logo Agente é um metodo abstrato que implementa 4 metodos não abstratos
public abstract class Agente {
    /*
     * Os atributos na linguagem UML são caracterizados por terem uma designação, um tipo e uma visibilidade
     * A visibilidade  pode ser publica(+), protegida(#) ou privada(-)
     * os pacotes são representados por (~)
     */

    //Contem uma instancia  privada da Interface Ambiente
    private Ambiente ambiente;
    
    //instancia privada da Interface controlo
    //no Uml é indicado que existe uma composição de Controlo em Agente
    //como não é indicado o numero, então, por omissão é 1
    private Controlo controlo;


    //metodo publico +
    public Agente(Ambiente ambiente,Controlo controlo){
        this.ambiente = ambiente;
        this.controlo = controlo;   
    }

    //metodo publico +
    public void executar(){
        Percepcao percecao = percepcionar();
        Accao accao = controlo.processar(percecao);
        actuar(accao);
    }

    //metodo protegido #
    protected Percepcao percepcionar(){
        Evento evento = ambiente.observar();
        return new Percepcao(evento);

    }

    //metodo protegido #
    protected void actuar(Accao accao){
        if(accao != null){
            ambiente.executar(accao.getComando());
        }
    }
}
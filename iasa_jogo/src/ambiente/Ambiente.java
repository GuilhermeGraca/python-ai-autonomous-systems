package ambiente;

/*
 * A interface Ambiente tem dependencia das interdaces
 * Evento e Comando, são apenas instanciadas e não herdadas
 */
/*
 * Todos os ficheiros do primeiro projeto foram criados com base nos UMLs fornecidos nos slides do P1-iasa-proj
 * 
 * UML(Unified Modeling Language) é uma ligua universal de modelação de sistemas, que é orientada para a concepção de software
 * de uma forma organidade e sistema, permitindo a visualização do sistema de forma clara
 * 
 * A linguagem UML contem mecanismos de extensão, podendo estes serem:
 * Estériotipos, que atribuem um significado especifico a um elemento base. Notação «Estéreotipo»
 * Propriedades, que definem propriedades dos elementos, por exemplo o autor ou o status de uma classe. Notação: {Propriedade}
 * Restrições, que especificam a semantica ou condições que se devem verificar entre os elementos. Notação: {Restrição}
 * 
 * A linguagem UML pode ainda conter Adornos, que contem info textual ou grafica que indica aspectos expecificos,por exemplo, nomes de classes
 * são assinalados a negrito e nome de objetos são sublinhados a negrito e atributos de metodos estáticos são sublinhados. Pode tambem conter
 * Comentários, que são textos referentes a elementos do modelo, que não são considerados parte do modelo, mas que ajudam a compreender
 */
public interface Ambiente {
    //todos os metodos são publicos
    public void evoluir();
    public Evento observar();
    public void executar(Comando comando);
}

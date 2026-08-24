package ambiente;

//O uso de interfaçes no projeto é uma boa forma de garantir o encapsulamento de uma parte o sistema em relação ao exterior,
//diminuindo assim a complexidade do sistema

//esta interface é instanciada (dependencia) pela interface Ambiente
public interface Comando {
    public void mostrar();
}
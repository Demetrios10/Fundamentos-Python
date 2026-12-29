"""Exemplo independente de fundamentos de Python."""


def main() -> None:
    # variaveis
    # variaveis são usadas para armazenar valores e podem
    # ser usadas para realizar operações matematicas ou para exibir informações na tela

    nome_completo = "Demetrios Alves Da Silva"
    print(nome_completo)

    soma_dois_numeros = 10 + 20
    print(soma_dois_numeros)

    # isso é possível , pois estamos concatenando uma string com outra string ,
    # usando a função str() para converter o numero inteiro em uma string
    print(nome_completo + " tem " + str(soma_dois_numeros) + " anos")

    # sempre use nomes de variaveis significativos para
    # facilitar a leitura do código e evitar confusões

    nome = "Demetrios"
    idade = 39
    cidade = "São Paulo"
    maior_de_idade = True

    print(" o nome dele é " + nome)
    print(" ele tem " + str(idade) + " anos")
    print(" ele mora em " + cidade)
    print(" Ele é maior de idade ? " + str(maior_de_idade))


if __name__ == "__main__":
    main()

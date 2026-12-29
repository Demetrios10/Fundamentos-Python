"""Exemplo independente de fundamentos de Python."""


def main() -> None:
    # exercicio de variaveis , declaracão e atribuição de variaveis

    nome = "Demetrios"
    sobrenome = "Alves Da Silva"
    idade = 39
    ano_nascimento = 1986
    altura_em_metros = 1.75
    cidade_natal = "São Paulo"
    nome_dos_pais = "Valquiria e Antonio"
    maior_de_idade = idade >= 18
    nome_carro_favorito = "Porsche 911"
    comida_favorita = "Pizza"
    cor_favorita = "Azul"

    print("O nome completo é " + nome + " " + sobrenome)
    print("Ele tem " + str(idade) + " anos")
    print("Ele nasceu em " + str(ano_nascimento))
    print("Ele é maior de idade: " + str(maior_de_idade))
    print("Ele mede " + str(altura_em_metros) + " metros")
    print("Ele nasceu na cidade de " + cidade_natal)
    print("O nome dos pais dele são " + nome_dos_pais)
    print("Ele é maior de idade ? " + str(maior_de_idade))
    print("O carro favorito dele é " + nome_carro_favorito)
    print("A comida favorita dele é " + comida_favorita)
    print("A cor favorita dele é " + cor_favorita)


if __name__ == "__main__":
    main()

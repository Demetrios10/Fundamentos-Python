"""Exemplo independente de fundamentos de Python."""


def main() -> None:
    # Operador = in = esta em

    nome = input('Digite seu nome: ')
    nomes = ['Maria', 'João', 'Pedro', 'Ana', 'Carla']

    if nome in nomes:
        print('Nome encontrado!')
    else:
        print('Nome não encontrado!')


if __name__ == "__main__":
    main()

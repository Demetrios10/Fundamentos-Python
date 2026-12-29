"""Aula 09: operadores aritméticos e comparação do resto da divisão."""


def main() -> None:
    primeiro_numero = 20
    segundo_numero = 20

    soma = primeiro_numero + segundo_numero
    diferenca = primeiro_numero - segundo_numero
    produto = primeiro_numero * segundo_numero
    quociente = primeiro_numero / segundo_numero
    quociente_inteiro = primeiro_numero // segundo_numero
    resto = primeiro_numero % segundo_numero
    potencia = primeiro_numero ** segundo_numero

    print(soma)
    print(diferenca)
    print(produto)
    print(quociente)
    print(quociente_inteiro)
    print(resto)
    print(potencia)

    # Se o resto for zero, a divisão é exata.
    print(10 % 8 == 0)
    print(10 % 5 == 0)

    valor_joao = 10
    valor_maria = 40

    print("A soma do valor dos dois é de: " + str(valor_joao + valor_maria))
    print("A subtração do valor dos dois é de: " + str(valor_joao - valor_maria))
    print("A multiplicação do valor dos dois é de: " + str(valor_joao * valor_maria))
    print("A divisão do valor dos dois é de: " + str(valor_joao / valor_maria))
    print("A divisão inteira do valor dos dois é de: " + str(valor_joao // valor_maria))
    print("O resto da divisão do valor dos dois é de: " + str(valor_joao % valor_maria))


if __name__ == "__main__":
    main()

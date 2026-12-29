"""Aula 27: constantes e condições de um radar simplificado."""

LIMITE_VELOCIDADE = 60
POSICAO_RADAR = 150


def avaliar_velocidade(velocidade, posicao_carro):
    """Classifique a velocidade somente no ponto exato de medição."""
    if posicao_carro != POSICAO_RADAR:
        return "Carro fora do ponto de medição; sem avaliação de velocidade."

    if velocidade > LIMITE_VELOCIDADE:
        return "Acima do limite no ponto de medição."

    return "Dentro do limite no ponto de medição."


def main() -> None:
    velocidade = 200
    posicao_carro = 200
    print(avaliar_velocidade(velocidade, posicao_carro))


if __name__ == "__main__":
    main()

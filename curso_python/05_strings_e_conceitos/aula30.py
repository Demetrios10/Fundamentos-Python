"""Aula 30: métodos de strings retornam novos valores."""


def main() -> None:
    texto = "demetrios"
    print(texto.capitalize())
    print(texto.count("e"))
    print(texto.upper())
    print(texto)  # O texto original permanece igual.


if __name__ == "__main__":
    main()

"""Regressões da normalização de entradas nos exemplos de condicionais."""

import unittest

from test_aulas import executar


class TestEntradas(unittest.TestCase):
    def test_aula15_normaliza_resposta(self):
        casos = (
            (" SIM ", "Você digitou Sim"),
            (" S ", "Você digitou Sim"),
            (" NÃO ", "Você digitou Não"),
            ("n", "Você digitou Não"),
            ("", "Resposta inválida"),
            ("talvez", "Resposta inválida"),
        )
        for entrada, esperado in casos:
            with self.subTest(entrada=entrada):
                resultado = executar(15, entrada + "\n")
                self.assertEqual(resultado.returncode, 0, resultado.stderr)
                self.assertIn(esperado, resultado.stdout)

    def test_aula20_distingue_vogal_e_consoante(self):
        for entrada, esperado in (
            (" A ", "Vogal"),
            ("e", "Vogal"),
            ("B", "Letra que não é uma das vogais"),
        ):
            with self.subTest(entrada=entrada):
                resultado = executar(20, entrada + "\n")
                self.assertEqual(resultado.returncode, 0, resultado.stderr)
                self.assertIn(esperado, resultado.stdout)

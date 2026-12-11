"""Verificação das aulas por execução e das entradas de maior risco."""

import runpy
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
AULAS = sorted((ROOT / "curso_python").glob("*/*.py"))


def caminho_da_aula(numero):
    nome_arquivo = f"aula{numero:02}.py"
    return next(caminho for caminho in AULAS if caminho.name == nome_arquivo)


def executar_python(argumentos, entrada=""):
    return subprocess.run(
        [sys.executable, "-X", "utf8", *argumentos],
        input=entrada,
        capture_output=True,
        encoding="utf-8",
        timeout=5,
        check=False,
    )


def executar(numero, entrada=""):
    return executar_python([str(caminho_da_aula(numero))], entrada)


def carregar_aula(numero):
    return runpy.run_path(str(caminho_da_aula(numero)))



class TestAulas(unittest.TestCase):
    def test_numeracao_das_aulas_e_contigua_e_sem_duplicatas(self):
        numeros = sorted(int(caminho.stem.removeprefix("aula")) for caminho in AULAS)
        self.assertEqual(numeros, list(range(1, 34)))
        self.assertEqual(len(set(AULAS)), 33)

    def test_33_aulas_executam(self):
        entradas = {12: "Pessoa\n1,75\n70\n", 14: "Pessoa\nTeste\n",
                    15: "sim\n", 17: "Demetrios\n", 19: "s\n95120\n",
                    20: "a\n", 21: "123456\n", 22: "Maria\n",
                    23: "b\n", 24: "Pessoa\nTeste\n", 26: "2,5\n"}
        self.assertEqual(len(AULAS), 33)
        for caminho in AULAS:
            n = int(caminho.stem[4:])
            with self.subTest(aula=n):
                resultado = executar(n, entradas.get(n, ""))
                self.assertEqual(resultado.returncode, 0, resultado.stderr)

    def test_importar_nao_imprime_nem_pede_entrada(self):
        for caminho in AULAS:
            with self.subTest(aula=caminho.stem):
                codigo = "import runpy, sys; runpy.run_path(sys.argv[1])"
                resultado = executar_python(["-c", codigo, str(caminho)])
                self.assertEqual(resultado.returncode, 0, resultado.stderr)
                self.assertEqual(resultado.stdout, "")
                self.assertEqual(resultado.stderr, "")

    def test_imc_rejeita_zero_negativos_e_nao_finitos(self):
        calcular_imc = carregar_aula(12)["calcular_imc"]
        self.assertAlmostEqual(calcular_imc(70, 1.75), 22.857142857)
        for peso, altura in [(70, 0), (-1, 1.75), (70, -1),
                             (float("nan"), 1.75), (70, float("inf"))]:
            with self.subTest(peso=peso, altura=altura), self.assertRaises(ValueError):
                calcular_imc(peso, altura)

    def test_imc_invalido_nao_encerra_com_excecao(self):
        for entrada in ["Pessoa\n0\n70\n", "Pessoa\nabc\n"]:
            r = executar(12, entrada)
            self.assertEqual(r.returncode, 0)
            self.assertIn("Entrada inválida", r.stdout)

    def test_senha_textual_nao_causa_erro(self):
        r = executar(19, "s\nabc\n")
        self.assertEqual(r.returncode, 0)
        self.assertIn("Sair", r.stdout)

    def test_sim_abreviada_e_normalizada(self):
        self.assertIn("Entrar", executar(19, " S \n95120\n").stdout)

    def test_rejeita_nao_letras(self):
        for aula in (20, 23):
            for entrada in ("12\n", "\n", "ab\n"):
                self.assertIn("Entrada inválida", executar(aula, entrada).stdout)

    def test_conversao_com_virgula_e_erro(self):
        self.assertIn("5.0", executar(26, "2,5\n").stdout)
        self.assertIn("Entrada inválida", executar(26, "abc\n").stdout)

    def test_operadores_aritmeticos_exibem_resultados_e_divisibilidade(self):
        resultado = executar(9)
        self.assertEqual(resultado.returncode, 0, resultado.stderr)
        self.assertEqual(
            resultado.stdout.splitlines()[:9],
            ["40", "0", "400", "1.0", "1", "0", str(20 ** 20), "False", "True"],
        )

    def test_radar_avalia_somente_no_ponto_de_medicao(self):
        avaliar_velocidade = carregar_aula(27)["avaliar_velocidade"]
        casos = (
            (200, 149, "Carro fora do ponto de medição; sem avaliação de velocidade."),
            (60, 150, "Dentro do limite no ponto de medição."),
            (61, 150, "Acima do limite no ponto de medição."),
            (200, 151, "Carro fora do ponto de medição; sem avaliação de velocidade."),
        )
        for velocidade, posicao, mensagem in casos:
            with self.subTest(velocidade=velocidade, posicao=posicao):
                self.assertEqual(avaliar_velocidade(velocidade, posicao), mensagem)

    def test_precedencia_corrigida(self):
        saida = executar(11).stdout.splitlines()
        self.assertEqual(saida, ["610", "900", "570", "590.0",
                                 "600.0", "309.7", "58"])


if __name__ == "__main__":
    unittest.main()

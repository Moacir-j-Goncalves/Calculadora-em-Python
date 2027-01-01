
import unittest

from src.logica.operacoes import calcular_expressao


class TestCalcularExpressao(unittest.TestCase):

    # Operações básicas
    def test_soma(self):
        self.assertEqual(calcular_expressao("10 + 5"), 15)

    def test_subtracao(self):
        self.assertEqual(calcular_expressao("10 - 5"), 5)

    def test_multiplicacao(self):
        self.assertEqual(calcular_expressao("10 * 5"), 50)

    def test_divisao(self):
        self.assertEqual(calcular_expressao("10 / 2"), 5)

    def test_modulo(self):
        self.assertEqual(calcular_expressao("10 % 3"), 1)

    # Expressões compostas
    def test_parenteses(self):
        self.assertEqual(calcular_expressao("(10 + 5) * 2"), 30)

    def test_negativo(self):
        self.assertEqual(calcular_expressao("-10 + 5"), -5)

    # Tratamento de erros
    def test_divisao_por_zero(self):
        with self.assertRaises(ZeroDivisionError):
            calcular_expressao("10 / 0")

    def test_expressao_vazia(self):
        with self.assertRaises(ValueError):
            calcular_expressao("")

    def test_operacao_nao_permitida(self):
        with self.assertRaises(ValueError):
            calcular_expressao("2 ** 3")

    def test_texto_invalido(self):
        with self.assertRaises(ValueError):
            calcular_expressao("abc")

    def test_booleano(self):
        with self.assertRaises(ValueError):
            calcular_expressao("True")


if __name__ == "__main__":
    unittest.main()

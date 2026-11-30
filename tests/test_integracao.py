import unittest
from src.sistema import construir, avaliar, comparar
from src.regex_parser import ErroRegex

class Integracao(unittest.TestCase):
    def test_professor(self):
        maquinas = construir("(a|b)*c", "abc")
        afn, afd, minimo = maquinas
        self.assertEqual((afn.quantidadeDeEstados(), afn.quantidadeDeTransicoes(),
                          afn.quantidadeDeTransicoesVazias()), (10, 12, 9))
        self.assertEqual(minimo.quantidadeDeEstados(), 3)
        self.assertEqual(afd.quantidadeDeEstados(), 5)
        self.assertEqual(comparar(maquinas, 4), (121, 15))
        for cadeia, esperado in [("ababac", True), ("abab", False), ("", False),
                                  ("c", True), ("cc", False), ("ca", False)]:
            self.assertEqual(avaliar(maquinas, cadeia), (esperado,)*3)

    def test_erros(self):
        with self.assertRaises(ErroRegex):
            construir("a(", "ab")
        with self.assertRaisesRegex(ValueError, "posição 2"):
            avaliar(construir("a*", "ab"), "ax")

    def test_crescimento(self):
        maquinas = construir("(a|b)*a" + "(a|b)"*4, "ab")
        self.assertEqual(maquinas[2].quantidadeDeEstados(), 32)
        comparar(maquinas, 7)
        print("Experimento AFD:", maquinas[1].quantidadeDeEstados())

    def test_operadores(self):
        for p, s, esperado in [("a+", "aa", True), ("a?", "", True),
                               (".*a", "bba", True), (r"\d+", "12", True)]:
            alfabeto = "0123456789" if p == r"\d+" else "ab"
            self.assertEqual(avaliar(construir(p, alfabeto), s), (esperado,)*3)

if __name__ == "__main__":
    unittest.main()

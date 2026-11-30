"""Executa os testes históricos e os testes de integração."""
import unittest
from tests import test_regex, test_afn, test_automato, test_integracao

def main():
    suite = unittest.TestSuite()
    for modulo in (test_regex, test_afn, test_automato):
        for nome in sorted(vars(modulo)):
            if nome.startswith("testar_"):
                suite.addTest(unittest.FunctionTestCase(getattr(modulo, nome)))
    suite.addTests(unittest.defaultTestLoader.loadTestsFromModule(test_integracao))
    return 0 if unittest.TextTestRunner(verbosity=2).run(suite).wasSuccessful() else 1

if __name__ == "__main__":
    raise SystemExit(main())

"""Determinização por subconjuntos alcançáveis."""
from dataclasses import dataclass
from collections import deque
from .afn import EPSILON, QUALQUER

@dataclass
class Afd:
    alfabeto: tuple
    transicoes: dict
    inicial: int
    finais: set

    def quantidadeDeEstados(self):
        return len(self.transicoes)

    def aceita(self, cadeia):
        estado = self.inicial
        for simbolo in cadeia:
            if simbolo not in self.alfabeto:
                return False
            estado = self.transicoes[estado][simbolo]
        return estado in self.finais

def determinizar(afn, alfabeto):
    alfabeto = tuple(sorted(set(alfabeto)))
    inicial = frozenset(afn.fechoVazio({afn.inicial}))
    ids = {inicial: 0}
    fila = deque([inicial])
    transicoes, finais = {}, set()
    while fila:
        conjunto = fila.popleft()
        estado = ids[conjunto]
        if afn.aceitacao in conjunto:
            finais.add(estado)
        transicoes[estado] = {}
        for simbolo in alfabeto:
            destinos = {t.destino for q in conjunto for t in afn.transicoes[q]
                        if t.simbolo != EPSILON and t.simbolo in (simbolo, QUALQUER)}
            alvo = frozenset(afn.fechoVazio(destinos))
            if alvo not in ids:
                ids[alvo] = len(ids)
                fila.append(alvo)
            transicoes[estado][simbolo] = ids[alvo]
    return Afd(alfabeto, transicoes, 0, finais)

"""Minimização por refinamento de partições de um AFD completo."""
from .afd import Afd

def minimizar(afd):
    estados = set(afd.transicoes)
    grupos = [g for g in (afd.finais & estados, estados - afd.finais) if g]
    while True:
        indice = {q: i for i, g in enumerate(grupos) for q in g}
        novos = []
        for grupo in grupos:
            classes = {}
            for q in sorted(grupo):
                assinatura = tuple(indice[afd.transicoes[q][s]] for s in afd.alfabeto)
                classes.setdefault(assinatura, set()).add(q)
            novos.extend(classes.values())
        if len(novos) == len(grupos):
            break
        grupos = novos
    indice = {q: i for i, g in enumerate(novos) for q in g}
    transicoes = {i: {s: indice[afd.transicoes[min(g)][s]] for s in afd.alfabeto}
                  for i, g in enumerate(novos)}
    return Afd(afd.alfabeto, transicoes, indice[afd.inicial],
               {indice[q] for q in afd.finais})

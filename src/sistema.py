"""Integra parser, Thompson, determinização e minimização."""
from itertools import product
from .regex_parser import analisar_regex
from .afn import construirAfn, EPSILON, QUALQUER
from .afd import determinizar
from .minimizacao import minimizar

def construir(padrao, alfabeto):
    if EPSILON in alfabeto:
        raise ValueError("O marcador epsilon é reservado.")
    arvore = analisar_regex(padrao)
    afn = construirAfn(arvore)
    literais = {t.simbolo for linha in afn.transicoes for t in linha
                if t.simbolo not in (EPSILON, QUALQUER)}
    if not literais <= set(alfabeto):
        raise ValueError("Símbolos do padrão fora do alfabeto: " + repr(sorted(literais - set(alfabeto))))
    afd = determinizar(afn, alfabeto)
    return afn, afd, minimizar(afd)

def avaliar(maquinas, cadeia):
    afn, afd, minimo = maquinas
    for i, s in enumerate(cadeia):
        if s not in afd.alfabeto:
            raise ValueError(f"Símbolo {s!r} fora do alfabeto na posição {i+1}.")
    return afn.simular(cadeia)[0], afd.aceita(cadeia), minimo.aceita(cadeia)

def comparar(maquinas, limite):
    if limite < 0:
        raise ValueError("Limite negativo.")
    total = aceitas = 0
    for n in range(limite + 1):
        for p in product(maquinas[1].alfabeto, repeat=n):
            cadeia = "".join(p)
            resultados = avaliar(maquinas, cadeia)
            if len(set(resultados)) != 1:
                raise AssertionError(f"Divergência em {cadeia!r}: {resultados}")
            total += 1
            aceitas += resultados[0]
    return total, aceitas

# Experimento de determinização

Previsão anterior à execução: para `(a|b)*a(a|b)(a|b)(a|b)(a|b)` sobre `ab`, esperamos 33 estados no AFD por subconjuntos (um inicial distinto e 32 configurações de sufixo), e 32 no mínimo. A linguagem exige que o quinto símbolo a partir do fim seja a. Cada configuração distingue cinco bits de histórico; prefixos curtos equivalem a preenchimento por b. Thompson pode manter estados distintos mesmo quando equivalentes.

## Resultado observado em 30/11/2026

Executado pelo grupo no Windows, em terminal PowerShell:

```
python main.py "(a|b)*a(a|b)(a|b)(a|b)(a|b)" "aaaaa" --alfabeto ab --comparar 7
```

AFN: 34 estados, 40 transições, 29 vazias. AFD: 33 estados. AFD mínimo: 32 estados. As três máquinas aceitaram a cadeia. Das 255 cadeias enumeradas, 112 foram aceitas e nenhuma divergiu. A previsão de 33 e 32 foi confirmada sem diferença. Embora haja 34 estados no AFN, o crescimento relevante é em relação ao comprimento do histórico: cinco bits exigem 32 classes distintas; aumentar esse comprimento pode duplicar o número de classes a cada símbolo adicional.


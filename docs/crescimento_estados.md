# Experimento de determinização

Previsão anterior à execução: para `(a|b)*a(a|b)(a|b)(a|b)(a|b)` sobre `ab`, esperamos 33 estados no AFD por subconjuntos (um inicial distinto e 32 configurações de sufixo), e 32 no mínimo. A linguagem exige que o quinto símbolo a partir do fim seja a. Cada configuração distingue cinco bits de histórico; prefixos curtos equivalem a preenchimento por b. Thompson pode manter estados distintos mesmo quando equivalentes.

Resultado experimental: ainda não executado. O comando e a verificação serão incluídos na integração.

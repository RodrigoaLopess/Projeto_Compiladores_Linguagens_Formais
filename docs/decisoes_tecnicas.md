# Decisões técnicas

| Decisão | Escolha | Alternativa descartada e razão |
|---|---|---|
| Núcleo | Símbolo, vazio, coringa, concatenação, alternância e estrela; + e ? reduzidos pelo parser | Implementar + e ? separadamente em cada máquina duplicaria regras |
| Tabela de transição | Listas de arestas no AFN e dicionários por estado e símbolo no AFD | Matriz densa no AFN desperdiçaria espaço; no AFD o dicionário permite acesso direto por símbolo |
| Conjuntos | set no fecho e frozenset como chave na determinização | Listas exigiriam ordenação e remoção de duplicatas para identificar subconjuntos |
| Estado de erro | Subconjunto vazio alcançável, com transições para si | AFD parcial não possui função de transição total e dificulta o refinamento |

A minimização começa separando finais e não finais e refina pelas assinaturas de destinos até estabilizar. O AFD é construído somente com estados alcançáveis.

O arquivo histórico automato.py menciona uma estrutura equivalente à fornecida pelo professor. O grupo deve confirmar se houve cópia de trechos, indicar a fonte exata e descrever alterações; não é possível deduzir autoria pelo comentário. As novas rotinas implementam algoritmos clássicos de Thompson, construção de subconjuntos e refinamento de partições.

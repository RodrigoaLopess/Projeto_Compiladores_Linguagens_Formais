# DrawLang — Projeto Integrador

Reconhecedor de padrões da DrawLang, em Python 3.10+ sem dependências externas. O padrão é analisado manualmente, convertido em árvore, AFN de Thompson, AFD completo por subconjuntos e AFD mínimo por refinamento de partições. As três máquinas são simuladas.

## Executar em Windows, Linux ou macOS

Não há compilação nativa necessária. Na raiz do repositório:

```
python -m compileall -q main.py src tests run_tests.py
python main.py "(a|b)*c" ababac --alfabeto abc --comparar 4
python run_tests.py
```

Use python3 ou py se o executável Python local tiver outro nome.

Saída observada no Windows em 30/11/2026:

```
Estados AFN: 10
Transições AFN: 12
Transições vazias: 9
Estados AFD: 5
Estados AFD mínimo: 3
AFN: ACEITA
AFD: ACEITA
AFD mínimo: ACEITA
Comparação: 121 cadeias, 15 aceitas, 0 divergências
```

A cadeia vazia pode ser passada como "". O alfabeto é uma sequência de caracteres sem separadores. O coringa consome qualquer símbolo desse alfabeto. Padrões inválidos e símbolos fora do alfabeto geram mensagens de erro. A posição da cadeia começa em 1.

## Componentes

- src/regex_parser.py: parser manual, árvore e reduções.
- src/afn.py: Thompson, fecho epsilon, simulação AFN.
- src/afd.py: determinização e simulação AFD completo.
- src/minimizacao.py: refinamento de partições.
- src/sistema.py: integração, validação, comparação.
- src/automato.py: implementação histórica de capturas, complementar.
- tests/: casos históricos e novos testes integrados.
- run_tests.py: executor multiplataforma de todos os testes.

## Autoverificação

A comparação enumera todas as cadeias até o comprimento indicado, incluindo a vazia. Uma divergência é um defeito certo; a concordância é evidência limitada, não prova formal para cadeias arbitrariamente longas. O experimento de crescimento está em docs/crescimento_estados.md.

## Documentação

- [Descrição da linguagem](docs/descricao_linguagem.md)
- [Gramática](docs/02_gramatica.txt)
- [Expressões regulares](docs/03_expressoes_regulares.md)
- [AFN](docs/04_afn.md)
- [Decisões técnicas](docs/decisoes_tecnicas.md)
- [Testes externos](docs/testes_externos.md)

## Limitações

O sistema final reconhece padrões, não interpreta comandos gráficos completos. A minimização preserva aceitação, não capturas; as capturas permanecem na implementação histórica. Classes gerais de caracteres, retroreferências e quantificadores com chaves não são implementados. O leitor de exemplos .drw aceita comandos QUANDO LINHA CASA em uma única linha. A determinização pode consumir memória exponencial. A origem exata de eventual código reaproveitado do professor precisa ser confirmada pelo grupo. Os testes externos por outra pessoa ainda precisam ser realizados e documentados. Os 12 testes automáticos passaram no Windows em 30/11/2026; os dois exemplos integrados também passaram. A validação automática em Linux passou; a execução anterior em Windows falhou na clonagem, antes de testar o código. A compatibilidade do checkout corrigido ainda precisa ser confirmada.

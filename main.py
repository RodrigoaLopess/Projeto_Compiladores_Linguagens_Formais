import argparse
from src.regex_parser import ErroRegex
from src.sistema import construir, avaliar, comparar

def main():
    parser = argparse.ArgumentParser(description="Reconhecedor DrawLang")
    parser.add_argument("padrao")
    parser.add_argument("cadeia")
    parser.add_argument("--alfabeto", required=True, help="Símbolos do alfabeto, sem separadores")
    parser.add_argument("--comparar", type=int, metavar="N")
    args = parser.parse_args()
    try:
        maquinas = construir(args.padrao, args.alfabeto)
        afn, afd, minimo = maquinas
        print("Estados AFN:", afn.quantidadeDeEstados())
        print("Transições AFN:", afn.quantidadeDeTransicoes())
        print("Transições vazias:", afn.quantidadeDeTransicoesVazias())
        print("Estados AFD:", afd.quantidadeDeEstados())
        print("Estados AFD mínimo:", minimo.quantidadeDeEstados())
        resultados = avaliar(maquinas, args.cadeia)
        if len(set(resultados)) != 1:
            raise AssertionError("Máquinas divergentes.")
        for nome, aceita in zip(("AFN", "AFD", "AFD mínimo"), resultados):
            print(nome + ":", "ACEITA" if aceita else "REJEITA")
        if args.comparar is not None:
            total, aceitas = comparar(maquinas, args.comparar)
            print(f"Comparação: {total} cadeias, {aceitas} aceitas, 0 divergências")
        return 0
    except ErroRegex as erro:
        print(f"ERRO na posição {erro.posicao+1}: {erro}")
    except (ValueError, AssertionError, RecursionError) as erro:
        print("ERRO:", erro)
    return 1

if __name__ == "__main__":
    raise SystemExit(main())

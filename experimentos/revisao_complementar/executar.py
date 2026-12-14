"""Executa a revisão complementar sem alterar as entradas nem as referências.

Use --sem-php só para a parte Python e --sem-manifesto apenas no desenvolvimento.
Os resultados da execução ficam em reexecucao/.
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
SCRIPTS = BASE_DIR / "scripts"
sys.path.insert(0, str(SCRIPTS))

import catalogo  # noqa: E402
import cobertura  # noqa: E402
import triangulacao  # noqa: E402
import manifesto  # noqa: E402
import modelos  # noqa: E402
import sensibilidade  # noqa: E402
import verificar  # noqa: E402


def main() -> int:
    parser = argparse.ArgumentParser(description="Reexecuta e confere o pacote público.")
    parser.add_argument("--sem-php", action="store_true", help="não executa os casos do motor PHP")
    parser.add_argument(
        "--sem-manifesto",
        action="store_true",
        help="omite a verificação do MANIFESTO_SHA256.txt",
    )
    args = parser.parse_args()

    if not args.sem_manifesto:
        manifesto.conferir()
    print("1/5 catálogo e contagens")
    catalogo.main()

    print("2/5 sensibilidade, bootstrap e decomposição")
    sensibilidade.main()
    cobertura.main()
    triangulacao.main()

    print("3/5 modelos de previsão")
    if args.sem_php:
        print("   casos PHP ignorados (--sem-php)")
    else:
        modelos.testes()
    modelos.verificar_modelos()

    print("4/5 manifesto")
    if args.sem_manifesto:
        print("   conferência do manifesto ignorada (--sem-manifesto)")
    else:
        manifesto.conferir()

    print("5/5 controles cruzados")
    checks = verificar.main(sem_php=args.sem_php, conferir_manifesto=not args.sem_manifesto)
    falhas = sum(1 for c in checks if c["resultado"] != "conforme")
    print(f"Concluído: {len(checks)} controles, {falhas} falhas.")
    return 1 if falhas else 0


if __name__ == "__main__":
    raise SystemExit(main())

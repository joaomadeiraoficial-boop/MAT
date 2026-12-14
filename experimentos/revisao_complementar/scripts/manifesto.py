"""Verificação autônoma do pacote público.

Sem argumentos: confere o manifesto existente.
Com ``--gerar``: regrava o manifesto interno e depois confere.
Com ``--publicacao``: confere também as duas listas de hashes da raiz.

O diretório ``reexecucao/`` é artefato local e fica fora do manifesto.
"""
from __future__ import annotations

import hashlib
import re
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
MANIFESTO = BASE_DIR / "MANIFESTO_SHA256.txt"


def hash_arquivo(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for bloco in iter(lambda: f.read(1 << 20), b""):
            h.update(bloco)
    return h.hexdigest()


def arquivos() -> list[Path]:
    return sorted(
        p
        for p in BASE_DIR.rglob("*")
        if p.is_file()
        and "__pycache__" not in p.parts
        and "reexecucao" not in p.parts
        and p != MANIFESTO
    )


def conferir_links() -> None:
    for md in sorted(BASE_DIR.rglob("*.md")):
        if "__pycache__" in md.parts or "reexecucao" in md.parts:
            continue
        texto = md.read_text(encoding="utf-8-sig")
        for link in re.findall(r"\]\(([^)]+)\)", texto):
            if link.startswith(("http://", "https://", "mailto:", "#")):
                continue
            alvo = (md.parent / link.split("#")[0]).resolve()
            if not alvo.exists():
                raise RuntimeError(f"Link quebrado em {md.relative_to(BASE_DIR)}: {link}")


def gerar() -> None:
    linhas = [
        f"{hash_arquivo(p)}  {p.relative_to(BASE_DIR).as_posix()}\n"
        for p in arquivos()
    ]
    MANIFESTO.write_text("".join(linhas), encoding="utf-8", newline="\n")


def conferir() -> None:
    conferir_links()
    if not MANIFESTO.exists():
        raise RuntimeError("MANIFESTO_SHA256.txt ausente; execute com --gerar")
    esperado = {
        linha[66:]: linha[:64]
        for linha in MANIFESTO.read_text(encoding="utf-8-sig").splitlines()
        if linha.strip()
    }
    atual = {
        p.relative_to(BASE_DIR).as_posix(): hash_arquivo(p)
        for p in arquivos()
    }
    if esperado != atual:
        diferentes = sorted(
            k for k in set(esperado) | set(atual) if esperado.get(k) != atual.get(k)
        )
        raise RuntimeError("Diferenças no manifesto: " + ", ".join(diferentes))
    print(f"SHA-256 verificado para {len(atual)} arquivos; links relativos conferidos")


def conferir_publicacao() -> None:
    raiz = BASE_DIR.parents[1].resolve()
    for nome in ("MANIFESTO_ADICOES_SHA256.txt", "MANIFESTO_PUBLICACAO_SHA256.txt"):
        vistos = set()
        for linha in (raiz / nome).read_text(encoding="utf-8-sig").splitlines():
            if not linha.strip():
                continue
            digest, caminho = linha.split(None, 1)
            arquivo = (raiz / caminho).resolve()
            if (not arquivo.is_relative_to(raiz) or arquivo in vistos
                    or not arquivo.is_file() or hash_arquivo(arquivo) != digest):
                raise RuntimeError(f"Falha de integridade em {nome}, arquivo {caminho}")
            vistos.add(arquivo)
        if not vistos:
            raise RuntimeError(f"Manifesto vazio em {nome}")
        print(f"{nome} conferido em {len(vistos)} arquivos")


def main() -> None:
    if "--gerar" in sys.argv:
        gerar()
    conferir()
    if "--publicacao" in sys.argv:
        conferir_publicacao()


if __name__ == "__main__":
    main()

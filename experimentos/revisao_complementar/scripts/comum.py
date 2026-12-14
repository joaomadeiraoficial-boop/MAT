"""Utilitários comuns do pacote público de revisão complementar.

Somente biblioteca padrão e NumPy. Nenhuma conexão com banco, rede ou IA.
"""
from __future__ import annotations

import csv
import hashlib
import json
import math
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
REPO = BASE_DIR.parents[1]
DADOS = BASE_DIR / "dados"
RESULTADOS = BASE_DIR / "resultados"
REEXEC = BASE_DIR / "reexecucao"

CODES = (
    "impacto_difusao",
    "impacto_magnitude",
    "impacto_alcance",
    "impacto_persistencia",
    "conf_rastreabilidade",
    "conf_independencia",
    "conf_datacao",
    "conf_consistencia",
    "fund_pervasividade",
    "fund_aprimoramento",
    "fund_complementaridade",
)

MODELOS = (
    "sem_avanco",
    "linear50",
    "linear100",
    "exponencial50",
    "exponencial100",
    "aceleracao",
    "amortecida",
    "mediana",
    "impeto",
    "logistico",
    "gompertz",
)

HORIZONTES = (10, 25, 50, 100)

EXPECTED = {
    "A": {
        "candidatos": 800,
        "elegiveis": 667,
        "aprovados": 543,
        "provisorios": 556,
        "evidencia_insuficiente": 265,
        "homologados": 0,
    },
    "B": {
        "candidatos": 1538,
        "elegiveis": 1292,
        "aprovados": 1140,
        "provisorios": 556,
        "evidencia_insuficiente": 265,
        "homologados": 0,
    },
}

K_ESPERADOS_SEM_PROVISORIOS = {
    "B": {
        "elegiveis": 736,
        "K1900": 116.0012818287037,
        "K1950": 205.27828993055556,
        "K2000": 374.29669270833335,
        "K2026": 405.525775462963,
    }
}

JANELAS = (
    ("ate_1700", 1700),
    ("1701-1800", 1800),
    ("1801-1900", 1900),
    ("1901-1950", 1950),
    ("1951-2000", 2000),
    ("2001-2026", 2026),
)


def load_base(base: str) -> list[dict]:
    """Carrega os dados numéricos reduzidos de A ou B."""
    name = f"base_{base.lower()}.json"
    path = DADOS / name
    with path.open(encoding="utf-8") as f:
        data = json.load(f)
    rows = data["candidatos"]
    if len(rows) != EXPECTED[base]["candidatos"]:
        raise ValueError(f"{base}: esperados {EXPECTED[base]['candidatos']} registros, obtidos {len(rows)}")
    return rows


def load_meta(base: str) -> dict:
    name = f"base_{base.lower()}.json"
    with (DADOS / name).open(encoding="utf-8") as f:
        return json.load(f)["_meta"]


def elegiveis(rows: list[dict]) -> list[dict]:
    return [r for r in rows if r["elegivel"]]


def notas_validas(r: dict) -> bool:
    return all(r["notas"].get(c) in (1, 2, 3) for c in CODES)


def motivo_inelegibilidade(r: dict) -> str | None:
    if r["estado"] == "REJEITADO":
        return "rejeitado"
    if not notas_validas(r):
        return "sem_11_notas"
    if r["ano"] is None:
        return "sem_data"
    if r["ano"] > 2026:
        return "futuro"
    return None


def peso_de_notas(notas: dict) -> float:
    """Peso vigente: (I/10)^2 * C * F, com notas inteiras de 1 a 3."""
    m = [notas[c] for c in CODES]
    if any(v not in (1, 2, 3) for v in m):
        raise ValueError("Peso exige as 11 notas válidas.")
    imp = sum(m[:4])
    conf = sum(m[4:8])
    fund = sum(m[8:])
    i = 1 + 9 * imp / 12
    c = conf / 12
    f = 1 + 0.5 * fund / 9
    return (i / 10) ** 2 * c * f


def peso_sem_persistencia(notas: dict) -> float:
    """Cenário C: remove a nota de persistência e reescala o impacto para 3 notas."""
    m = [notas[c] for c in CODES]
    if any(v not in (1, 2, 3) for v in m):
        raise ValueError("Cenário exige as 11 notas válidas.")
    imp = sum(m[:3])  # persistência fora; média das três restantes
    conf = sum(m[4:8])
    fund = sum(m[8:])
    i = 1 + imp  # equivale a 1 + 9 * (4/3 * imp) / 12
    c = conf / 12
    f = 1 + 0.5 * fund / 9
    return (i / 10) ** 2 * c * f


def k_value(rows: list[dict], ano: int, peso_key: str = "peso") -> float:
    return float(sum(r[peso_key] for r in rows if r["ano"] is not None and r["ano"] <= ano))


def k_series(rows: list[dict], anos=(1900, 1950, 2000, 2026), peso_key: str = "peso") -> dict:
    values = {f"K{t}": k_value(rows, t, peso_key) for t in anos}
    values["V1"] = (values["K1950"] - values["K1900"]) / 50
    values["V2"] = (values["K2000"] - values["K1950"]) / 50
    return values


def janela(ano: int | None) -> str:
    if ano is None:
        return "sem_ano"
    for label, limite in JANELAS:
        if ano <= limite:
            return label
    return "2001-2026"


def read_csv(path: Path) -> list[dict]:
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def write_csv(path: Path, rows: list[dict], fieldnames: list[str] | None = None) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if fieldnames is None:
        fieldnames = list(dict.fromkeys(k for r in rows for k in r))
    with path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def write_json(path: Path, obj) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def assert_close(a, b, tol: float = 1e-9, label: str = "") -> None:
    try:
        if not math.isclose(float(a), float(b), rel_tol=0.0, abs_tol=tol):
            raise AssertionError(f"{label}: {a!r} != {b!r} (tol={tol})")
    except (TypeError, ValueError):
        if a != b:
            raise AssertionError(f"{label}: {a!r} != {b!r}")


def php_binary() -> str | None:
    """Localiza PHP CLI sem presumir um caminho fixo."""
    import os
    import shutil

    env = os.environ.get("PHP")
    if env and Path(env).is_file():
        return env
    return shutil.which("php")


def registros_com_pagina():
    """Associa páginas impressas aos elegíveis. Campo vazio indica ausência de página."""
    linhas = read_csv(DADOS / "paginas_catalogo.csv")
    paginas = {(r["base"], r["id"]): int(r["pagina_livro"] or 0) for r in linhas}
    if len(linhas) != len(paginas):
        raise ValueError("Referência de página repetida")
    saida = []
    for b in ("A", "B"):
        for r in elegiveis(load_base(b)):
            p = paginas.pop((b, r["id"]))
            if not 0 <= p <= 440:
                raise ValueError("Página fora da edição de referência")
            saida.append(dict(base=b, id=r["id"], ano=r["ano"], peso=r["peso"], pagina_livro=p))
    if paginas:
        raise ValueError("Há referências sem registro elegível correspondente")
    return saida

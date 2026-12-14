"""Sensibilidade, tabela de contagem e decomposição da ampliação.

Usa somente os dados reduzidos e as tabelas agregadas publicadas.
"""
from __future__ import annotations

import collections
import json
from pathlib import Path

import numpy as np

from comum import (
    BASE_DIR,
    CODES,
    REEXEC,
    RESULTADOS,
    assert_close,
    elegiveis,
    janela,
    k_series,
    load_base,
    peso_de_notas,
    peso_sem_persistencia,
    read_csv,
    write_csv,
)

SCENARIOS = {
    "A_vigente": "vigente",
    "B_fixa_2": "fixa_2",
    "C_sem_persistencia": "sem_persistencia",
}


def pesos_cenario(r: dict, cenario: str) -> float:
    if cenario == "vigente":
        return r["peso"]
    notas = dict(r["notas"])
    if cenario == "fixa_2":
        notas["impacto_persistencia"] = 2
        return peso_de_notas(notas)
    if cenario == "sem_persistencia":
        return peso_sem_persistencia(notas)
    raise ValueError(cenario)


def persistencia() -> list[dict]:
    saida = []
    for base in ("A", "B"):
        rows = elegiveis(load_base(base))
        for rotulo, cenario in SCENARIOS.items():
            work = [{"ano": r["ano"], "peso": pesos_cenario(r, cenario)} for r in rows]
            z = k_series(work)
            saida.append({"versao": base, "cenario": rotulo, "n": len(rows), **z})
    arquivo = BASE_DIR / "SENSIBILIDADE_PERSISTENCIA.csv"
    if arquivo.exists():
        arq = read_csv(arquivo)
        for r in saida:
            a = next(
                x
                for x in arq
                if x["versao"] == r["versao"] and x["cenario"] == r["cenario"]
            )
            for campo in ("K1900", "K1950", "K2000", "K2026", "V1", "V2"):
                assert_close(float(a[campo]), r[campo], 1e-9, f"{r['versao']}/{r['cenario']}/{campo}")
            if int(a["n"]) != r["n"]:
                raise AssertionError(f"{r['versao']}/{r['cenario']}: n diferente")
    write_csv(REEXEC / "sensibilidade_persistencia.csv", saida)
    return saida


def confiabilidade() -> list[dict]:
    saida = []
    for base in ("A", "B"):
        rows = elegiveis(load_base(base))
        grupos = collections.defaultdict(list)
        for r in rows:
            grupos[janela(r["ano"])].append(r)
        for periodo, grupo in grupos.items():
            m = np.array([[r["notas"][c] for c in CODES] for r in grupo], float)
            u = (1 + 9 * m[:, :4].sum(1) / 12) / 10
            c = m[:, 4:8].sum(1) / 12
            f = 1 + 0.5 * m[:, 8:].sum(1) / 9
            k = float(sum(r["peso"] for r in grupo))
            sem_c = float((u * u * f).sum())
            saida.append(
                {
                    "base": base,
                    "periodo": periodo,
                    "n": len(grupo),
                    "prov": sum(1 for r in grupo if r["provisorio"]),
                    "Cmedio": float(c.mean()),
                    "K": k,
                    "sem_C": sem_c,
                    "atenuacao": 1 - k / sem_c,
                    "persistencia": float(m[:, 3].mean()),
                }
            )
    arquivo = RESULTADOS / "confiabilidade.csv"
    if arquivo.exists():
        arq = read_csv(arquivo)
        for r in saida:
            a = next(x for x in arq if x["base"] == r["base"] and x["periodo"] == r["periodo"])
            for campo in ("Cmedio", "K", "sem_C", "atenuacao", "persistencia"):
                assert_close(float(a[campo]), r[campo], 1e-9, f"confiabilidade {r['base']}/{r['periodo']}/{campo}")
            if int(a["n"]) != r["n"] or int(a["prov"]) != r["prov"]:
                raise AssertionError(f"confiabilidade {r['base']}/{r['periodo']}: contagem diferente")
    write_csv(REEXEC / "confiabilidade.csv", saida)
    return saida


def _matriz_anual(rows: list[dict]) -> np.ndarray:
    y = np.array([r["ano"] for r in rows], int)
    w = np.array([r["peso"] for r in rows], float)
    return np.array([[w[y == t].sum() for t in range(l + 1, l + 51)] for l in (1900, 1950)], float)


def bootstrap_blocos() -> list[dict]:
    T = {b: _matriz_anual(elegiveis(load_base(b))) for b in ("B", "A")}
    sim = []
    intervalos = []
    for L in (2, 5, 10):
        rng = np.random.default_rng(20261213 + L)
        starts = rng.integers(0, 50, size=(5000, 2, 50 // L, 1))
        idx = ((starts + np.arange(L)) % 50).reshape(5000, 2, 50)
        res = {}
        for b in ("B", "A"):
            res[b] = np.array([T[b][j][idx[:, j]].mean(axis=-1) for j in (0, 1)]).T
        for b in ("B", "A"):
            dv = res[b][:, 1] - res[b][:, 0]
            for i, v in enumerate(dv):
                sim.append(
                    {
                        "versao": b,
                        "L": L,
                        "rep": i,
                        "V1": res[b][i, 0],
                        "V2": res[b][i, 1],
                        "dV": v,
                    }
                )
            intervalos.append(
                {
                    "versao": b,
                    "metodo": "blocos",
                    "L": L,
                    "semente": 20261213 + L,
                    "n_sim": len(dv),
                    "observado": T[b][1].mean() - T[b][0].mean(),
                    "q025": float(np.quantile(dv, 0.025)),
                    "mediana": float(np.median(dv)),
                    "q975": float(np.quantile(dv, 0.975)),
                    "proporcao_dV_positivo": float((dv > 0).mean()),
                }
            )

    arquivo = RESULTADOS / "bootstrap_blocos.csv"
    if arquivo.exists():
        arq = read_csv(arquivo)
        if len(arq) != 30000 or len(sim) != 30000:
            raise AssertionError("bootstrap_blocos.csv deveria ter 30.000 réplicas")
        por_chave = {(r["versao"], int(float(r["L"])), int(r["rep"])): r for r in arq}
        for r in sim:
            a = por_chave[(r["versao"], r["L"], r["rep"])]
            assert_close(float(a["dV"]), r["dV"], 1e-9, "bootstrap dV")
            assert_close(float(a["V1"]), r["V1"], 1e-9, "bootstrap V1")
            assert_close(float(a["V2"]), r["V2"], 1e-9, "bootstrap V2")

    arquivo = RESULTADOS / "intervalos.csv"
    if arquivo.exists():
        arq = read_csv(arquivo)
        for r in intervalos:
            a = next(
                x
                for x in arq
                if x["versao"] == r["versao"]
                and x["metodo"] == "blocos"
                and int(float(x["L"])) == r["L"]
            )
            for campo in ("q025", "mediana", "q975", "observado", "proporcao_dV_positivo"):
                assert_close(float(a[campo]), r[campo], 1e-9, f"intervalo {r['versao']}/{r['L']}/{campo}")

    write_csv(REEXEC / "intervalos_blocos.csv", intervalos)
    return intervalos


def comparacao_contagem() -> list[dict]:
    arquivo = RESULTADOS / "mesmo_alvo_cortes.csv"
    if not arquivo.exists():
        return []
    rows = read_csv(arquivo)
    grupos = collections.defaultdict(list)
    for r in rows:
        grupos[(r["versao"], r["modelo"], int(r["h"]))].append(r)
    saida = []
    for (versao, modelo, h), grupo in grupos.items():
        n = len(grupo)
        obs = sum(float(r["obs_K"]) for r in grupo)
        ek = [float(r["erro_abs_K"]) for r in grupo]
        ec = [float(r["erro_abs_conv"]) for r in grupo]
        wape_k = 100 * sum(ek) / obs
        wape_c = 100 * sum(ec) / obs
        saida.append(
            {
                "versao": versao,
                "modelo": modelo,
                "h": h,
                "n": n,
                "WAPE_K_pct": wape_k,
                "WAPE_N_convertida_pct": wape_c,
                "MAE_K": sum(ek) / n,
                "MAE_N_convertida": sum(ec) / n,
                "vantagem_K_pp": wape_c - wape_k,
                "menor_erro_K": sum(a < b - 1e-10 for a, b in zip(ek, ec)),
                "menor_erro_convertida": sum(b < a - 1e-10 for a, b in zip(ek, ec)),
                "empates": sum(abs(a - b) <= 1e-10 for a, b in zip(ek, ec)),
            }
        )
    arquivo = BASE_DIR / "COMPARACAO_CONTAGEM.csv"
    if arquivo.exists():
        arq = read_csv(arquivo)
        if len(arq) != 88 or len(saida) != 88:
            raise AssertionError("COMPARACAO_CONTAGEM.csv deveria ter 88 linhas")
        por_chave = {(r["versao"], r["modelo"], int(r["h"])): r for r in arq}
        for r in saida:
            a = por_chave[(r["versao"], r["modelo"], r["h"])]
            for campo in ("WAPE_K_pct", "WAPE_N_convertida_pct", "MAE_K", "MAE_N_convertida", "vantagem_K_pp"):
                assert_close(float(a[campo]), r[campo], 1e-9, f"contagem {r['versao']}/{r['modelo']}/{r['h']}/{campo}")
            for campo in ("n", "menor_erro_K", "menor_erro_convertida", "empates"):
                if int(a[campo]) != r[campo]:
                    raise AssertionError(f"contagem {r['versao']}/{r['modelo']}/{r['h']}/{campo}")
    write_csv(REEXEC / "comparacao_contagem.csv", saida)
    return saida


def decomposicao() -> dict:
    A = load_base("A")
    B = load_base("B")
    ids_a = {r["id"] for r in A}
    novos = [r for r in B if r["id"] not in ids_a and r["elegivel"]]
    g1 = [r["peso"] for r in novos if 1901 <= r["ano"] <= 1950]
    g2 = [r["peso"] for r in novos if 1951 <= r["ano"] <= 2000]
    n1, n2 = len(g1), len(g2)
    m1, m2 = sum(g1) / n1, sum(g2) / n2
    qtd = (n2 - n1) * (m1 + m2) / 100
    media = (m2 - m1) * (n1 + n2) / 100
    z = {r["versao"]: r for r in persistencia() if r["cenario"] == "A_vigente"}
    dv_a = z["A"]["V2"] - z["A"]["V1"]
    dv_b = z["B"]["V2"] - z["B"]["V1"]
    out = {
        "n1": n1,
        "n2": n2,
        "peso_medio_1": m1,
        "peso_medio_2": m2,
        "delta_V_A": dv_a,
        "delta_V_B": dv_b,
        "efeito_quantidade": qtd,
        "efeito_peso_medio": media,
        "mudanca_delta_V": qtd + media,
    }
    arquivo = RESULTADOS / "decomposicao_ampliacao.csv"
    if arquivo.exists():
        a = read_csv(arquivo)[0]
        for campo, valor in out.items():
            assert_close(float(a[campo]), valor, 1e-9, f"decomposição/{campo}")
    write_csv(REEXEC / "decomposicao_ampliacao.csv", [out])
    return out


def duplicacoes_agregadas() -> None:
    """Confere apenas as linhas de referência; a lista de pares é privada."""
    arquivo = RESULTADOS / "sensibilidade_duplicacoes.csv"
    if not arquivo.exists():
        return
    rows = read_csv(arquivo)
    for base in ("A", "B"):
        ref = next(r for r in rows if r["versao"] == base and r["cenario"].lower().startswith("refer"))
        el = elegiveis(load_base(base))
        z = k_series(el)
        if int(ref["excluidos"]) != 0 or int(ref["n"]) != len(el):
            raise AssertionError(f"duplicações/{base}: linha de referência com contagem diferente")
        for campo in ("K1900", "K1950", "K2000", "K2026", "V1", "V2"):
            assert_close(float(ref[campo]), z[campo], 1e-9, f"duplicações/{base}/{campo}")


def main() -> dict:
    persistencia()
    confiabilidade()
    intervalos = bootstrap_blocos()
    comparacao_contagem()
    dec = decomposicao()
    duplicacoes_agregadas()
    print(
        "sensibilidade: persistência, confiabilidade, bootstrap, contagem e decomposição conferidos; "
        f"{len(intervalos)} intervalos de blocos"
    )
    return {"intervalos": intervalos, "decomposicao": dec}


if __name__ == "__main__":
    main()

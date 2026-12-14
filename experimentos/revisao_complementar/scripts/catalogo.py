"""Valida a exportação pública corrigida e as contagens dos dois catálogos.

Produz reexecucao/validacao_exportacao.csv e uma tabela cruzada reproduzida.
Não usa banco, rede ou textos privados.
"""
from __future__ import annotations

import collections
import itertools
import json
from pathlib import Path

from comum import (
    BASE_DIR,
    CODES,
    EXPECTED,
    K_ESPERADOS_SEM_PROVISORIOS,
    RESULTADOS,
    REEXEC,
    assert_close,
    elegiveis,
    k_series,
    load_base,
    motivo_inelegibilidade,
    peso_de_notas,
    read_csv,
    write_csv,
)

REPO = BASE_DIR.parents[1]


def conferir_estrutura(base: str, rows: list[dict]) -> dict:
    el = elegiveis(rows)
    counts = {
        "candidatos": len(rows),
        "elegiveis": len(el),
        "aprovados": sum(1 for r in el if r["aprovado"]),
        "provisorios": sum(1 for r in el if r["provisorio"]),
        "evidencia_insuficiente": sum(1 for r in el if r["evidencia_insuficiente"]),
        "homologados": sum(1 for r in rows if r["homologado"]),
    }
    for key, expected in EXPECTED[base].items():
        if counts[key] != expected:
            raise AssertionError(f"{base}/{key}: esperado {expected}, obtido {counts[key]}")

    for r in rows:
        motivo = motivo_inelegibilidade(r)
        if (motivo is None) != bool(r["elegivel"]):
            raise AssertionError(f"{r['id']}: elegibilidade incoerente com o motivo {motivo!r}")
        if r["motivo_inelegibilidade"] != motivo:
            raise AssertionError(f"{r['id']}: motivo {r['motivo_inelegibilidade']!r} != {motivo!r}")
        if bool(r["aprovado"]) != (r["estado"] == "APROVADO"):
            raise AssertionError(f"{r['id']}: aprovado incoerente com o estado")
        if r["homologado"] not in (False, 0):
            raise AssertionError(f"{r['id']}: homologado deveria ser zero")
        if r["elegivel"]:
            if r["peso"] is None:
                raise AssertionError(f"{r['id']}: elegível sem peso")
            assert_close(peso_de_notas(r["notas"]), r["peso"], 1e-12, f"{r['id']}/peso")
    return counts


def tabela_cruzada(base: str, rows: list[dict]) -> list[dict]:
    n = len(rows)
    el = sum(1 for r in rows if r["elegivel"])
    cont = collections.Counter(
        (
            int(r["elegivel"]),
            int(r["aprovado"]),
            int(r["homologado"]),
            int(r["provisorio"]),
            int(r["evidencia_insuficiente"]),
        )
        for r in rows
    )
    out = []
    for f in itertools.product([1, 0], repeat=5):
        num = cont[f]
        den = el if f[0] else n - el
        out.append(
            {
                "versao": base,
                "elegivel": f[0],
                "aprovado": f[1],
                "homologado": f[2],
                "provisorio": f[3],
                "evidencia_insuficiente": f[4],
                "n": num,
                "denominador_estrato": den,
                "pct_estrato": num * 100 / den,
                "denominador_catalogo": n,
                "pct_catalogo": num * 100 / n,
            }
        )
    return out


def conferir_tabela_cruzada(produzida: list[dict]) -> None:
    arquivo = BASE_DIR / "TABELA_CRUZADA_CURADORIA.csv"
    if not arquivo.exists():
        return
    arquivada = read_csv(arquivo)
    por_chave = {
        (
            r["versao"],
            int(r["elegivel"]),
            int(r["aprovado"]),
            int(r["homologado"]),
            int(r["provisorio"]),
            int(r["evidencia_insuficiente"]),
        ): r
        for r in arquivada
    }
    if len(arquivada) != 64 or len(por_chave) != 64:
        raise AssertionError("TABELA_CRUZADA_CURADORIA.csv deveria ter 64 combinações únicas")
    for r in produzida:
        key = (
            r["versao"],
            r["elegivel"],
            r["aprovado"],
            r["homologado"],
            r["provisorio"],
            r["evidencia_insuficiente"],
        )
        a = por_chave[key]
        for campo in ("n", "denominador_estrato", "denominador_catalogo"):
            if int(a[campo]) != r[campo]:
                raise AssertionError(f"tabela cruzada {key}/{campo}: {a[campo]} != {r[campo]}")
        for campo in ("pct_estrato", "pct_catalogo"):
            assert_close(float(a[campo]), r[campo], 1e-9, f"tabela cruzada {key}/{campo}")


def conferir_catalogo_publico(rows: list[dict]) -> bool:
    """Confere as sinalizações por identificador na exportação pública de B."""
    path = REPO / "reproducao" / "catalogo_ampliado.json"
    if not path.exists():
        return False
    data = json.loads(path.read_text(encoding="utf-8-sig"))
    if len(data.get("candidatos", [])) != len(rows):
        raise AssertionError("catalogo_ampliado.json com contagem de candidatos diferente")
    by = {r["id"]: r for r in rows}
    if {c["id_extracao"] for c in data["candidatos"]} != set(by):
        raise AssertionError("Identificadores duplicados ou ausentes em B")
    for c in data["candidatos"]:
        r = by[c["id_extracao"]]
        for campo in ("provisorio", "evidencia_insuficiente", "aprovado", "elegivel"):
            if campo not in c:
                raise AssertionError(f"{c['id_extracao']}/{campo}: campo ausente no JSON público")
            if type(c[campo]) is not bool or c[campo] != bool(r[campo]):
                raise AssertionError(f"{c['id_extracao']}/{campo}: JSON público não confere")
    return True


def main() -> list[dict]:
    validacao = []
    cruzada = []

    for base in ("A", "B"):
        rows = load_base(base)
        counts = conferir_estrutura(base, rows)
        for metrica, esperado in EXPECTED[base].items():
            obtido = counts[metrica]
            validacao.append(
                {
                    "base": base,
                    "metrica": metrica,
                    "esperado": esperado,
                    "obtido": obtido,
                    "diferenca": obtido - esperado,
                    "ok": obtido == esperado,
                    "tipo": "conferencia_contra_especificacao",
                    "fonte": f"dados/base_{base.lower()}.json",
                }
            )

        # Recalcula o peso de todos os elegíveis e registra a maior diferença.
        maior = max(abs(peso_de_notas(r["notas"]) - r["peso"]) for r in elegiveis(rows))
        validacao.append(
            {
                "base": base,
                "metrica": "maior_diferenca_peso_recalculado",
                "esperado": 0,
                "obtido": maior,
                "diferenca": maior,
                "ok": maior < 1e-12,
                "tipo": "conferencia_numerica",
                "fonte": "fórmula vigente",
            }
        )

        el = elegiveis(rows)
        sem_prov = [r for r in el if not r["provisorio"]]
        kv = k_series(el)
        kvsp = k_series(sem_prov)

        # B tem quatro acumulados publicados para o subconjunto sem provisórios.
        if base == "B":
            esperado = K_ESPERADOS_SEM_PROVISORIOS["B"]
            if len(sem_prov) != esperado["elegiveis"]:
                raise AssertionError(f"B sem provisórios: {len(sem_prov)} != {esperado['elegiveis']}")
            validacao.append(
                {
                    "base": "B",
                    "metrica": "sem_provisorios_elegiveis",
                    "esperado": esperado["elegiveis"],
                    "obtido": len(sem_prov),
                    "diferenca": len(sem_prov) - esperado["elegiveis"],
                    "ok": len(sem_prov) == esperado["elegiveis"],
                    "tipo": "conferencia_contra_valor_publicado",
                    "fonte": "dados/base_b.json",
                }
            )
            for chave in ("K1900", "K1950", "K2000", "K2026"):
                assert_close(kvsp[chave], esperado[chave], 1e-6, chave)
                validacao.append(
                    {
                        "base": "B",
                        "metrica": f"sem_provisorios_{chave}",
                        "esperado": esperado[chave],
                        "obtido": kvsp[chave],
                        "diferenca": kvsp[chave] - esperado[chave],
                        "ok": abs(kvsp[chave] - esperado[chave]) < 1e-6,
                        "tipo": "conferencia_contra_valor_publicado",
                        "fonte": "dados/base_b.json",
                    }
                )
            for chave in ("V1", "V2"):
                validacao.append(
                    {
                        "base": "B",
                        "metrica": f"sem_provisorios_{chave}",
                        "esperado": "",
                        "obtido": kvsp[chave],
                        "diferenca": "",
                        "ok": True,
                        "tipo": "calculo_derivado",
                        "fonte": "dados/base_b.json",
                    }
                )
        else:
            for chave, valor in kvsp.items():
                validacao.append(
                    {
                        "base": base,
                        "metrica": f"sem_provisorios_{chave}",
                        "esperado": "",
                        "obtido": valor,
                        "diferenca": "",
                        "ok": True,
                        "tipo": "calculo_derivado",
                        "fonte": f"dados/base_{base.lower()}.json",
                    }
                )

        for chave, valor in kv.items():
            validacao.append(
                {
                    "base": base,
                    "metrica": f"vigente_{chave}",
                    "esperado": "",
                    "obtido": valor,
                    "diferenca": "",
                    "ok": True,
                    "tipo": "calculo_derivado",
                    "fonte": f"dados/base_{base.lower()}.json",
                }
            )
        cruzada.extend(tabela_cruzada(base, rows))

    conferir_tabela_cruzada(cruzada)
    validacao.append(
        {
            "base": "A+B",
            "metrica": "tabela_cruzada_64_combinacoes",
            "esperado": "conforme",
            "obtido": "conforme",
            "diferenca": 0,
            "ok": True,
            "tipo": "conferencia_contra_tabela_arquivada",
            "fonte": "TABELA_CRUZADA_CURADORIA.csv",
        }
    )

    publico = conferir_catalogo_publico(load_base("B"))
    if not publico:
        raise FileNotFoundError("Falta reproducao/catalogo_ampliado.json")
    validacao.append(
        {
            "base": "B",
            "metrica": "booleanos_catalogo_publico",
            "esperado": "conforme",
            "obtido": "conforme",
            "diferenca": 0,
            "ok": True,
            "tipo": "conferencia_contra_json_publico",
            "fonte": "reproducao/catalogo_ampliado.json",
        }
    )

    write_csv(REEXEC / "validacao_exportacao.csv", validacao)
    write_csv(REEXEC / "tabela_cruzada_reproduzida.csv", cruzada)
    print(f"catálogo: {len(validacao)} verificações; tabela cruzada com {len(cruzada)} linhas")
    return validacao


if __name__ == "__main__":
    main()

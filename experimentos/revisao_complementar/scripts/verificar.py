"""Controles cruzados do pacote público.

Não refaz os cálculos pesados: confere os arquivos gerados em ``reexecucao/``
contra as tabelas arquivadas, valida as contagens, a estrutura dos dados
reduzidos, a proveniência e a ausência de campos textuais privados.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

import numpy as np

from comum import (
    BASE_DIR,
    CODES,
    EXPECTED,
    REPO,
    REEXEC,
    RESULTADOS,
    assert_close,
    elegiveis,
    janela,
    k_series,
    load_base,
    peso_de_notas,
    read_csv,
    sha256,
    write_csv,
)

CHECKS: list[dict] = []


def check(nome: str, condicao: bool, detalhe: str = "") -> None:
    CHECKS.append({"controle": nome, "resultado": "conforme" if condicao else "falha", "detalhe": detalhe})
    if not condicao:
        raise AssertionError(f"{nome}: {detalhe}")


def _tabela(nome: str) -> list[dict]:
    return read_csv(BASE_DIR / nome)


def _resultado(nome: str) -> list[dict]:
    return read_csv(RESULTADOS / nome)


def _reexec(nome: str) -> list[dict]:
    return read_csv(REEXEC / nome)


def conferir_dados_reduzidos() -> None:
    permitidos = {
        "id",
        "ano",
        "ano_original",
        "ano_validado",
        "estado",
        "elegivel",
        "motivo_inelegibilidade",
        "aprovado",
        "homologado",
        "provisorio",
        "evidencia_insuficiente",
        "peso",
        "notas",
    }
    for base in ("A", "B"):
        rows = load_base(base)
        check(f"dados/{base}/contagem", len(rows) == EXPECTED[base]["candidatos"], str(len(rows)))
        check(f"dados/{base}/ids_unicos", len({r["id"] for r in rows}) == len(rows))
        check(
            f"dados/{base}/padrao_id",
            all(re.fullmatch(r"(?:MCD-\d{5}|TEMP-R\d{2}-\d{3})", r["id"]) for r in rows),
        )
        for r in rows:
            if set(r) != permitidos:
                raise AssertionError(f"{r['id']}: campos inesperados {set(r) ^ permitidos}")
            if set(r["notas"]) != set(CODES):
                raise AssertionError(f"{r['id']}: critérios inesperados")
            if any(v is not None and v not in (1, 2, 3) for v in r["notas"].values()):
                raise AssertionError(f"{r['id']}: nota fora de 1..3")
            if r["elegivel"]:
                if any(v is None for v in r["notas"].values()):
                    raise AssertionError(f"{r['id']}: elegível sem as 11 notas")
                assert_close(peso_de_notas(r["notas"]), r["peso"], 1e-12, f"{r['id']}/peso")
            if r["homologado"] not in (False, 0):
                raise AssertionError(f"{r['id']}: homologado diferente de zero")
            if bool(r["aprovado"]) != (r["estado"] == "APROVADO"):
                raise AssertionError(f"{r['id']}: aprovado incoerente")
        check(f"dados/{base}/sem_texto", True, "somente campos numéricos e estados")
        meta = json.loads((BASE_DIR / "dados" / f"base_{base.lower()}.json").read_text(encoding="utf-8"))["_meta"]
        check(f"dados/{base}/meta", meta["base"] == base and meta["registros"] == len(rows))
        check(f"dados/{base}/nao_publica_titulos", "titulo" not in json.dumps(meta).lower())


def conferir_proveniencia() -> None:
    path = BASE_DIR / "dados" / "PROVENIENCIA.json"
    prov = json.loads(path.read_text(encoding="utf-8"))
    check("proveniencia/estrutura", all(k in prov for k in ("entradas_publicas", "entradas_privadas_nao_publicadas", "regras", "contagens")))
    for entrada in prov["entradas_publicas"]:
        check(f"proveniencia/hash/{entrada['arquivo']}", bool(re.fullmatch(r"[0-9a-f]{64}", entrada["sha256"])))
        p = REPO / entrada["arquivo"]
        if p.suffix == ".gz" and not p.exists():
            continue  # Os dumps são opcionais para a reprodução por JSON.
        check(f"proveniencia/confere/{entrada['arquivo']}", p.is_file() and sha256(p) == entrada["sha256"], "hash atual")
    for base in ("A", "B"):
        for chave, valor in EXPECTED[base].items():
            check(
                f"proveniencia/contagem/{base}/{chave}",
                prov["contagens"][base][chave] == valor,
                str(prov["contagens"][base][chave]),
            )
    check("proveniencia/regra_provisorio", "nota_minima_operacional" in prov["regras"]["provisorio"])
    check("proveniencia/regra_evidencia", "SEM_EVIDENCIA" in prov["regras"]["evidencia_insuficiente"])


def conferir_documentacao() -> None:
    for tabela in ("obra_partes", "obra_janelas", "obra_eras", "patentes_correlacoes", "duplicacoes_dirigidas"):
        original = _resultado(tabela + ".csv")
        atual = _reexec(tabela + ".csv")
        check(f"{tabela}/linhas", len(atual) == len(original) > 0)
        for i, (old, new) in enumerate(zip(original, atual, strict=True)):
            if set(old) != set(new):
                raise ValueError(f"Colunas diferentes em {tabela}")
            for campo, esperado in old.items():
                if esperado != new[campo]:
                    assert_close(new[campo], esperado, 1e-9, f"{tabela}/{i}/{campo}")
        check(f"{tabela}/conteudo", True, "Todos os campos comparados")


def conferir_validacao() -> None:
    rows = _reexec("validacao_exportacao.csv")
    check("validacao/linhas", len(rows) == 41, str(len(rows)))
    check("validacao/todas_ok", all(r["ok"].strip().lower() in {"true", "1"} for r in rows))
    esperado = {
        "K1900": 116.0012818287037,
        "K1950": 205.27828993055556,
        "K2000": 374.29669270833335,
        "K2026": 405.525775462963,
    }
    for chave, valor in esperado.items():
        r = next(x for x in rows if x["base"] == "B" and x["metrica"] == f"sem_provisorios_{chave}")
        assert_close(float(r["obtido"]), valor, 1e-6, chave)
    r = next(x for x in rows if x["base"] == "B" and x["metrica"] == "sem_provisorios_elegiveis")
    check("validacao/B_sem_provisorios", int(r["obtido"]) == 736, r["obtido"])


def conferir_tabela_cruzada() -> None:
    rows = _tabela("TABELA_CRUZADA_CURADORIA.csv")
    check("cruzada/linhas", len(rows) == 64, str(len(rows)))
    chaves = {
        (r["versao"], r["elegivel"], r["aprovado"], r["homologado"], r["provisorio"], r["evidencia_insuficiente"])
        for r in rows
    }
    check("cruzada/unicidade", len(chaves) == 64)
    check("cruzada/sem_homologacao", all(int(r["n"]) == 0 or r["homologado"] == "0" for r in rows))
    for r in rows:
        n = int(r["n"])
        den = int(r["denominador_estrato"])
        assert_close(n / den * 100, float(r["pct_estrato"]), 1e-9, "pct_estrato")
        assert_close(n / int(r["denominador_catalogo"]) * 100, float(r["pct_catalogo"]), 1e-9, "pct_catalogo")
    esperado = {
        "B": (1538, 1292, 1140, 556, 265, 439, 148, 265),
        "A": (800, 667, 543, 556, 265, 432, 148, 265),
    }
    for base, (total, eleg, aprov, prov, evid, aprov_prov, aprov_evid, prov_evid) in esperado.items():
        sub = [r for r in rows if r["versao"] == base]
        el = [r for r in sub if r["elegivel"] == "1"]
        check(f"cruzada/{base}/total", sum(int(r["n"]) for r in sub) == total)
        check(f"cruzada/{base}/elegiveis", sum(int(r["n"]) for r in el) == eleg)
        check(f"cruzada/{base}/aprovados", sum(int(r["n"]) * int(r["aprovado"]) for r in el) == aprov)
        check(f"cruzada/{base}/provisorios", sum(int(r["n"]) * int(r["provisorio"]) for r in el) == prov)
        check(f"cruzada/{base}/evidencia", sum(int(r["n"]) * int(r["evidencia_insuficiente"]) for r in el) == evid)
        check(f"cruzada/{base}/aprovado_provisorio", sum(int(r["n"]) * int(r["aprovado"]) * int(r["provisorio"]) for r in el) == aprov_prov)
        check(f"cruzada/{base}/aprovado_evidencia", sum(int(r["n"]) * int(r["aprovado"]) * int(r["evidencia_insuficiente"]) for r in el) == aprov_evid)
        check(f"cruzada/{base}/provisorio_evidencia", sum(int(r["n"]) * int(r["provisorio"]) * int(r["evidencia_insuficiente"]) for r in el) == prov_evid)


def conferir_sensibilidade() -> None:
    arq = _tabela("SENSIBILIDADE_PERSISTENCIA.csv")
    rec = _reexec("sensibilidade_persistencia.csv")
    check("sensibilidade/linhas", len(arq) == len(rec) == 6, f"{len(arq)}/{len(rec)}")
    por = {(r["versao"], r["cenario"]): r for r in rec}
    for a in arq:
        r = por[(a["versao"], a["cenario"])]
        for campo in ("K1900", "K1950", "K2000", "K2026", "V1", "V2"):
            assert_close(float(a[campo]), r[campo], 1e-9, f"{a['versao']}/{a['cenario']}/{campo}")
    b = [r for r in arq if r["versao"] == "B" and r["cenario"] == "A_vigente"][0]
    a = [r for r in arq if r["versao"] == "A" and r["cenario"] == "A_vigente"][0]
    check("sensibilidade/B_cresce", float(b["V2"]) > float(b["V1"]))
    check("sensibilidade/A_decresce", float(a["V2"]) < float(a["V1"]))


def conferir_confiabilidade() -> None:
    arq = _resultado("confiabilidade.csv")
    rec = _reexec("confiabilidade.csv")
    check("confiabilidade/linhas", len(arq) == len(rec) == 12, f"{len(arq)}/{len(rec)}")
    por = {(r["base"], r["periodo"]): r for r in rec}
    for a in arq:
        r = por[(a["base"], a["periodo"])]
        for campo in ("Cmedio", "K", "sem_C", "atenuacao", "persistencia"):
            assert_close(float(a[campo]), r[campo], 1e-9, f"{a['base']}/{a['periodo']}/{campo}")
        check(
            f"confiabilidade/{a['base']}/{a['periodo']}/n",
            int(a["n"]) == int(r["n"]) and int(a["prov"]) == int(r["prov"]),
        )


def conferir_bootstrap() -> None:
    arq = _resultado("bootstrap_blocos.csv")
    check("bootstrap/replicas", len(arq) == 30000, str(len(arq)))
    intervalos = _resultado("intervalos.csv")
    rec = _reexec("intervalos_blocos.csv")
    check("intervalos/linhas", len(intervalos) == 8 and len(rec) == 6, f"{len(intervalos)}/{len(rec)}")
    por = {(r["versao"], float(r["L"])): r for r in rec}
    for a in intervalos:
        if a["metodo"] != "blocos":
            continue
        r = por[(a["versao"], float(a["L"]))]
        for campo in ("q025", "mediana", "q975", "observado", "proporcao_dV_positivo"):
            assert_close(float(a[campo]), r[campo], 1e-9, f"intervalo/{a['versao']}/{a['L']}/{campo}")
        vals = [float(x["dV"]) for x in arq if x["versao"] == a["versao"] and float(x["L"]) == float(a["L"])]
        check(f"intervalos/{a['versao']}/{a['L']}/replicas", len(vals) == 5000, str(len(vals)))
        q = np.quantile(vals, [0.025, 0.5, 0.975])
        assert_close(q[0], float(a["q025"]), 1e-9, "q025")
        assert_close(q[1], float(a["mediana"]), 1e-9, "mediana")
        assert_close(q[2], float(a["q975"]), 1e-9, "q975")


def conferir_contagem() -> None:
    arq = _tabela("COMPARACAO_CONTAGEM.csv")
    rec = _reexec("comparacao_contagem.csv")
    check("contagem/linhas", len(arq) == len(rec) == 88, f"{len(arq)}/{len(rec)}")
    por = {(r["versao"], r["modelo"], int(r["h"])): r for r in rec}
    for a in arq:
        r = por[(a["versao"], a["modelo"], int(a["h"]))]
        for campo in ("WAPE_K_pct", "WAPE_N_convertida_pct", "MAE_K", "MAE_N_convertida", "vantagem_K_pp"):
            assert_close(float(a[campo]), r[campo], 1e-9, f"contagem/{campo}")
        for campo in ("n", "menor_erro_K", "menor_erro_convertida", "empates"):
            if int(a[campo]) != int(r[campo]):
                raise AssertionError(f"contagem/{campo}: {a[campo]} != {r[campo]}")
    cortes = _resultado("mesmo_alvo_cortes.csv")
    check("contagem/cortes", len(cortes) == sum(int(r["n"]) for r in arq) == 1053, str(len(cortes)))


def conferir_decomposicao() -> None:
    arq = _resultado("decomposicao_ampliacao.csv")[0]
    rec = _reexec("decomposicao_ampliacao.csv")[0]
    for campo, valor in rec.items():
        assert_close(float(arq[campo]), valor, 1e-9, campo)
    check("decomposicao/novos", int(rec["n1"]) + int(rec["n2"]) == 462, f"{rec['n1']}+{rec['n2']}")
    check(
        "decomposicao/efeito_quantidade",
        abs(float(rec["efeito_quantidade"]) - 1.8553633262817522) < 1e-9,
    )
    check(
        "decomposicao/efeito_peso",
        abs(float(rec["efeito_peso_medio"]) + 0.1503516943373078) < 1e-9,
    )


def conferir_catalogo_e_json() -> None:
    json_publico = {r["versao"]: r for r in _resultado("json_publico.csv")}
    check("json_publico/B_antes", int(json_publico["B"]["notas_provisorias"]) == 0)
    check("json_publico/B_mudanca", int(json_publico["B"]["mudancas_provisorio"]) == 556)
    check("json_publico/A", int(json_publico["A"]["notas_provisorias"]) == 556)
    for base in ("A", "B"):
        rows = load_base(base)
        el = elegiveis(rows)
        check(f"catalogo/{base}/elegiveis", len(el) == EXPECTED[base]["elegiveis"])
        check(f"catalogo/{base}/aprovados", sum(r["aprovado"] for r in el) == EXPECTED[base]["aprovados"])
        check(f"catalogo/{base}/provisorios", sum(r["provisorio"] for r in el) == EXPECTED[base]["provisorios"])
        check(f"catalogo/{base}/evidencia", sum(r["evidencia_insuficiente"] for r in el) == EXPECTED[base]["evidencia_insuficiente"])
        check(f"catalogo/{base}/homologados", sum(r["homologado"] for r in rows) == 0)


def conferir_intersecoes() -> None:
    rows = _resultado("intersecoes.csv")
    check("intersecoes/linhas", len(rows) == 66, str(len(rows)))
    indicadores = (
        "aprovados",
        "nao_aprovados",
        "homologados",
        "nao_homologados",
        "provisorios",
        "evidencia_insuficiente",
        "aprovado_provisorio",
        "aprovado_alerta",
        "provisorio_alerta",
        "sem_ambas_sinalizacoes",
        "aprovado_sem_ambas",
    )
    for base in ("B", "A"):
        dados = load_base(base)
        grupos = {
            "todos": dados,
            "elegíveis": [r for r in dados if r["elegivel"]],
            "inelegíveis": [r for r in dados if not r["elegivel"]],
        }
        for grupo, conjunto in grupos.items():
            for indicador in indicadores:
                r = next(x for x in rows if x["versao"] == base and x["grupo"] == grupo and x["indicador"] == indicador)
                if indicador == "aprovados":
                    n = sum(x["aprovado"] for x in conjunto)
                elif indicador == "nao_aprovados":
                    n = sum(not x["aprovado"] for x in conjunto)
                elif indicador == "homologados":
                    n = sum(x["homologado"] for x in conjunto)
                elif indicador == "nao_homologados":
                    n = sum(not x["homologado"] for x in conjunto)
                elif indicador == "provisorios":
                    n = sum(x["provisorio"] for x in conjunto)
                elif indicador == "evidencia_insuficiente":
                    n = sum(x["evidencia_insuficiente"] for x in conjunto)
                elif indicador == "aprovado_provisorio":
                    n = sum(x["aprovado"] and x["provisorio"] for x in conjunto)
                elif indicador == "aprovado_alerta":
                    n = sum(x["aprovado"] and x["evidencia_insuficiente"] for x in conjunto)
                elif indicador == "provisorio_alerta":
                    n = sum(x["provisorio"] and x["evidencia_insuficiente"] for x in conjunto)
                elif indicador == "sem_ambas_sinalizacoes":
                    n = sum(not x["provisorio"] and not x["evidencia_insuficiente"] for x in conjunto)
                else:
                    n = sum(x["aprovado"] and not x["provisorio"] and not x["evidencia_insuficiente"] for x in conjunto)
                if int(r["n"]) != n or int(r["denominador"]) != len(conjunto):
                    raise AssertionError(f"intersecoes/{base}/{grupo}/{indicador}: {r['n']} != {n}")
                assert_close(float(r["pct"]), n / len(conjunto) * 100 if conjunto else 0, 1e-9, "pct")


def conferir_cobertura() -> None:
    rows = _resultado("cobertura_nova.csv")
    check("cobertura/linhas", len(rows) == 6, str(len(rows)))
    A = load_base("A")
    B = load_base("B")
    ids = {r["id"] for r in A}
    novos = [r for r in B if r["id"] not in ids]
    check("cobertura/novos", len(novos) == 738, str(len(novos)))
    check("cobertura/novos_elegiveis", sum(r["elegivel"] for r in novos) == 625)
    def periodo(chave: str) -> str:
        return chave.replace("–", "-").replace("até 1700", "ate_1700")

    for row in rows:
        alvo = periodo(row["periodo"])
        grupo = [r for r in novos if janela(r["ano"]) == alvo]
        if len(grupo) != int(row["candidatos"]):
            raise AssertionError(f"cobertura/{row['periodo']}: candidatos")
        if sum(r["elegivel"] for r in grupo) != int(row["elegiveis"]):
            raise AssertionError(f"cobertura/{row['periodo']}: elegíveis")
        assert_close(sum(r["peso"] for r in grupo if r["elegivel"]), float(row["peso"]), 1e-9, "peso")


def conferir_duplicacoes() -> None:
    rows = _resultado("sensibilidade_duplicacoes.csv")
    check("duplicacoes/linhas", len(rows) == 11, str(len(rows)))
    for base in ("A", "B"):
        el = elegiveis(load_base(base))
        ref = next(r for r in rows if r["versao"] == base and r["cenario"].lower().startswith("refer"))
        check(f"duplicacoes/{base}/ref_n", int(ref["n"]) == len(el) and int(ref["excluidos"]) == 0)
        z = k_series(el)
        for campo in ("K1900", "K1950", "K2000", "K2026", "V1", "V2"):
            assert_close(float(ref[campo]), z[campo], 1e-9, f"duplicacoes/{base}/{campo}")
        for r in rows:
            if r["versao"] != base or r is ref:
                continue
            if int(r["n"]) != len(el) - int(r["excluidos"]):
                raise AssertionError(f"duplicacoes/{base}/{r['cenario']}: n")
            for campo in ("K1900", "K1950", "K2000", "K2026"):
                if float(r[campo]) > float(ref[campo]) + 1e-9:
                    raise AssertionError(f"duplicacoes/{base}/{r['cenario']}/{campo}: aumentou")
            assert_close(float(r["reducao_K"]), float(ref["K2026"]) - float(r["K2026"]), 1e-9, "reducao")
            assert_close(float(r["V1"]), (float(r["K1950"]) - float(r["K1900"])) / 50, 1e-9, "V1")
            assert_close(float(r["V2"]), (float(r["K2000"]) - float(r["K1950"])) / 50, 1e-9, "V2")


def conferir_taxas() -> None:
    rows = _resultado("taxas.csv")
    check("taxas/linhas", len(rows) == 4, str(len(rows)))
    for r in rows:
        el = elegiveis(load_base(r["versao"]))
        anos = np.array([x["ano"] for x in el], int)
        pesos = np.array([x["peso"] for x in el], float)
        ini, fim = int(r["inicio"]), int(r["fim"])
        k_ini = float(pesos[anos <= ini].sum())
        k_fim = float(pesos[anos <= fim].sum())
        n_ini = int((anos <= ini).sum())
        n_fim = int((anos <= fim).sum())
        assert_close(float(r["V_K"]), (k_fim - k_ini) / (fim - ini), 1e-9, "V_K")
        assert_close(float(r["V_N"]), (n_fim - n_ini) / (fim - ini), 1e-9, "V_N")
        assert_close(float(r["peso_ate_inicio"]), k_ini / n_ini, 1e-9, "peso_ate_inicio")
        assert_close(float(r["peso_observado"]), (k_fim - k_ini) / (n_fim - n_ini), 1e-9, "peso_observado")
        assert_close(float(r["V_N_convertida"]), (n_fim - n_ini) / (fim - ini) * (k_ini / n_ini), 1e-9, "V_N_convertida")
        assert_close(float(r["diferenca_mesma_unidade"]), float(r["V_K"]) - float(r["V_N_convertida"]), 1e-9, "diferenca")


def conferir_tabelas_auxiliares() -> None:
    correlacoes = _resultado("correlacoes.csv")
    check("correlacoes/linhas", len(correlacoes) == 10, str(len(correlacoes)))
    check("correlacoes/faixa", all(-1 <= float(r["pearson"]) <= 1 for r in correlacoes))

    janelas = _resultado("janelas_conferidas.csv")
    check("janelas/linhas", len(janelas) == 24, str(len(janelas)))
    check("janelas/ordem", all(float(r["li"]) <= float(r["v"]) <= float(r["ls"]) for r in janelas))

    dist = _resultado("persistencia_distribuicao.csv")
    check("distribuicao/linhas", len(dist) == 24, str(len(dist)))
    for r in dist:
        n = int(r["n"])
        check(f"distribuicao/{r['versao']}/{r['grupo']}/{r['periodo']}/soma", int(r["nota1"]) + int(r["nota2"]) + int(r["nota3"]) == n)
        for nota in (1, 2, 3):
            assert_close(float(r[f"pct_{nota}"]), 100 * int(r[f"nota{nota}"]) / n, 1e-9, "pct")
        assert_close(float(r["media"]), (int(r["nota1"]) + 2 * int(r["nota2"]) + 3 * int(r["nota3"])) / n, 1e-9, "media")
    for base, esperado_todos, esperado_sem in (("B", 1292, 736), ("A", 667, 111)):
        check(
            f"distribuicao/{base}/todos",
            sum(int(r["n"]) for r in dist if r["versao"] == base and r["grupo"] == "todos") == esperado_todos,
        )
        check(
            f"distribuicao/{base}/sem_provisorios",
            sum(int(r["n"]) for r in dist if r["versao"] == base and r["grupo"] == "sem_provisorios") == esperado_sem,
        )

    fixa = _resultado("persistencia_fixa_cortes.csv")
    check("persistencia_fixa/linhas", len(fixa) == 24, str(len(fixa)))
    for r in fixa:
        assert_close(float(r["erro"]), float(r["crescimento_previsto"]) - float(r["crescimento_real"]), 1e-9, "erro")
        if float(r["crescimento_real"]) > 0 and float(r["ape"]):
            assert_close(float(r["ape"]), 100 * abs(float(r["erro"])) / float(r["crescimento_real"]), 1e-9, "ape")

    perturbacoes = _resultado("perturbacoes.csv")
    check("perturbacoes/linhas", len(perturbacoes) == 18, str(len(perturbacoes)))
    check(
        "perturbacoes/ordem",
        all(float(r["q025"]) <= float(r["mediana"]) <= float(r["q975"]) for r in perturbacoes),
    )


def conferir_modelos(sem_php: bool = False) -> None:
    arq = _resultado("modelos.csv")
    rec = _reexec("modelos.csv")
    check("modelos/linhas", len(arq) == len(rec) == 176, f"{len(arq)}/{len(rec)}")
    por = {(r["versao"], r["serie"], r["modelo"], int(r["h"])): r for r in rec}
    for a in arq:
        r = por[(a["versao"], a["serie"], a["modelo"], int(a["h"]))]
        for campo in ("WAPE", "MAE", "vies"):
            assert_close(float(a[campo]), r[campo], 1e-8, f"modelos/{campo}")
        if int(a["n"]) != int(r["n"]):
            raise AssertionError(f"modelos/{a}: n")
        if int(a["subestimacoes"]) != int(r["subestimacoes"]):
            raise AssertionError(f"modelos/{a}: subestimacoes")

    conferencia = _resultado("conferencia_previsoes.csv")
    check("conferencia/linhas", len(conferencia) == 2109, str(len(conferencia)))
    check(
        "conferencia/diferenca",
        max(float(r["diferenca_abs"]) for r in conferencia) < 1e-8,
    )
    ausentes = _resultado("sem_previsao.csv")
    check("sem_previsao/linhas", len(ausentes) == 3, str(len(ausentes)))
    esperado = {
        ("B", "quadratica", "impeto", "1850", "100"),
        ("B", "quadratica", "impeto", "1875", "100"),
        ("B", "contagem", "impeto", "1900", "100"),
    }
    check(
        "sem_previsao/casos",
        {(r["versao"], r["serie"], r["modelo"], r["corte"], r["h"]) for r in ausentes} == esperado,
    )
    ajustes = _resultado("ajustes_saturacao.csv")
    check("ajustes/linhas", len(ajustes) == 104, str(len(ajustes)))
    check("ajustes/admissiveis", all(int(r["admissiveis"]) == 12 for r in ajustes))

    unitarios = _resultado("unitarios.csv")
    check("unitarios/linhas", len(unitarios) == 69, str(len(unitarios)))
    check("unitarios/ok", all(r["ok"].strip().lower() in {"true", "1"} for r in unitarios))
    check("unitarios/publicos", sum(1 for r in unitarios if r["motor"] == "publico") == 34)
    rec_path = REEXEC / "unitarios_publico.csv"
    if rec_path.exists():
        rec_unit = read_csv(rec_path)
        check("unitarios/reexec_linhas", len(rec_unit) == 34, str(len(rec_unit)))
        check("unitarios/reexec_ok", all(r["ok"] for r in rec_unit))
    else:
        check(
            "unitarios/reexec",
            sem_php,
            "reexecução PHP ausente sem a opção sem_php",
        )


def conferir_manifesto_e_links(conferir_manifesto: bool = True) -> None:
    # Links relativos dos documentos Markdown, sem exigir rede.
    for md in sorted(BASE_DIR.rglob("*.md")):
        if "reexecucao" in md.parts or "__pycache__" in md.parts:
            continue
        texto = md.read_text(encoding="utf-8-sig")
        for link in re.findall(r"\]\(([^)]+)\)", texto):
            if link.startswith(("http://", "https://", "mailto:", "#")):
                continue
            alvo = (md.parent / link.split("#")[0]).resolve()
            if not alvo.exists():
                raise AssertionError(f"link relativo quebrado em {md.relative_to(BASE_DIR)}: {link}")
    check("links/relativos", True, "todos os links locais resolvem")

    manifesto = BASE_DIR / "MANIFESTO_SHA256.txt"
    if manifesto.exists() and conferir_manifesto:
        entradas = {
            linha[66:]: linha[:64]
            for linha in manifesto.read_text(encoding="utf-8-sig").splitlines()
            if linha.strip()
        }
        atuais = {
            p.relative_to(BASE_DIR).as_posix(): sha256(p)
            for p in sorted(BASE_DIR.rglob("*"))
            if p.is_file()
            and "reexecucao" not in p.parts
            and "__pycache__" not in p.parts
            and p != manifesto
        }
        check("manifesto/atual", entradas == atuais, "manifesto corresponde aos arquivos")


def conferir_privacidade() -> None:
    proibidos = re.compile(
        r"(?:password|passwd|senha|secret|api[_-]?key|token)\s*[:=]\s*['\"]?[^\s'\"<>]{4,}",
        re.IGNORECASE,
    )
    email = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
    chave_privada = re.compile(r"BEGIN (?:RSA |OPENSSH |EC )?PRIVATE KEY")
    for p in sorted(BASE_DIR.rglob("*")):
        if not p.is_file() or "reexecucao" in p.parts or "__pycache__" in p.parts:
            continue
        if p.suffix.lower() not in {".md", ".py", ".php", ".txt", ".json", ".csv"}:
            continue
        texto = p.read_text(encoding="utf-8-sig", errors="replace")
        if chave_privada.search(texto):
            raise AssertionError(f"chave privada em {p.relative_to(BASE_DIR)}")
        if email.search(texto):
            achado = email.search(texto).group(0)
            raise AssertionError(f"e-mail em {p.relative_to(BASE_DIR)}: {achado}")
        achado = proibidos.search(texto)
        if achado:
            raise AssertionError(f"possível credencial em {p.relative_to(BASE_DIR)}: {achado.group(0)[:40]}")
    check("privacidade/sem_credenciais", True, "sem e-mails, chaves ou atribuições de senha")


def main(sem_php: bool = False, conferir_manifesto: bool = True) -> list[dict]:
    CHECKS.clear()
    conferir_dados_reduzidos()
    conferir_proveniencia()
    conferir_validacao()
    conferir_tabela_cruzada()
    conferir_sensibilidade()
    conferir_confiabilidade()
    conferir_bootstrap()
    conferir_contagem()
    conferir_decomposicao()
    conferir_catalogo_e_json()
    conferir_intersecoes()
    conferir_cobertura()
    conferir_duplicacoes()
    conferir_taxas()
    conferir_tabelas_auxiliares()
    conferir_documentacao()
    conferir_modelos(sem_php=sem_php)
    conferir_privacidade()
    conferir_manifesto_e_links(conferir_manifesto=conferir_manifesto)
    write_csv(REEXEC / "verificacao_resumo.csv", CHECKS)
    falhas = [c for c in CHECKS if c["resultado"] != "conforme"]
    print(f"verificação: {len(CHECKS)} controles, {len(falhas)} falhas")
    return CHECKS


if __name__ == "__main__":
    main()

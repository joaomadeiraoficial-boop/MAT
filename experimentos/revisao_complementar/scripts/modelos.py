"""Testes do motor PHP e reprodução independente dos onze modelos.

O motor PHP usado é o arquivo público do repositório
(``MAT_Refinado_0_1/app/TemporisFinal.php``). A instalação local do MAT pode
conter outra versão; ela não é necessária nem chamada aqui.

Somente leitura: não altera dados, banco ou arquivos originais.
"""
from __future__ import annotations

import ast
import json
import os
import subprocess

import numpy as np

from comum import (
    BASE_DIR,
    HORIZONTES,
    MODELOS,
    REEXEC,
    RESULTADOS,
    assert_close,
    elegiveis,
    load_base,
    php_binary,
    read_csv,
    write_csv,
)

TOL = 1e-8


# ---------------------------------------------------------------------------
# Ponte com o motor PHP público
# ---------------------------------------------------------------------------

def _php_ambiente() -> dict:
    env = os.environ.copy()
    env["MAT_ROOT"] = str(BASE_DIR.parents[1])
    return env


def executar_testes_php() -> dict:
    php = php_binary()
    if php is None:
        raise RuntimeError(
            "PHP CLI não encontrado. Defina a variável PHP com o caminho do executável "
            "ou instale o PHP para reexecutar os casos unitários do motor."
        )
    script = BASE_DIR / "scripts" / "testes.php"
    saida = subprocess.check_output(
        [php, str(script)],
        env=_php_ambiente(),
        cwd=str(BASE_DIR),
        text=True,
        encoding="utf-8",
    )
    return json.loads(saida)


def _mesmo(real, esperado, tol: float = 1e-12) -> bool:
    if esperado is None:
        return real is None
    if isinstance(esperado, bool):
        return bool(real) == esperado
    if isinstance(esperado, (int, float)):
        return abs(float(real) - float(esperado)) <= tol
    if isinstance(esperado, (list, tuple)):
        return len(real) == len(esperado) and all(
            abs(float(a) - float(b)) <= tol for a, b in zip(real, esperado)
        )
    return real == esperado


def testes() -> list[dict]:
    z = executar_testes_php()
    casos: list[tuple[str, object]] = []

    for i, ref in enumerate(
        [
            [4, 1 / 3, 7 / 6, 14 / 225],
            [7, 2 / 3, 4 / 3, 98 / 225],
            [10, 1, 1.5, 1.5],
            [7, 0.75, 4 / 3, 0.49],
        ]
    ):
        casos.append((f"componentes_peso_{i}", ref))

    for chave, esperado in zip(
        ["total", "rejeitados", "sem_11_notas", "sem_data", "futuros", "elegiveis"],
        [8, 1, 1, 1, 1, 4],
    ):
        casos.append((chave, esperado))

    casos.extend(
        [
            ("k1699", 0),
            ("k1700", 1.1),
            ("k1749", 1.1),
            ("k1750", 1.3),
            ("k1800", 2.2),
            ("invertida", 2.2),
            ("precisao", 1),
            ("sem_hist", None),
            ("parcial", 3),
            ("curta_logistico", None),
            ("curta_gompertz", None),
            ("curta_impeto", None),
            ("h0", True),
            ("h201", True),
        ]
    )

    for grupo, chave, esperado in [
        ("plano", "n", 12),
        ("plano", "wape", None),
        ("plano", "mae", 0),
        ("misto", "n", 2),
        ("misto", "wape", 100),
        ("misto", "mae", 0.5),
        ("vazio", "n", 0),
        ("vazio", "wape", None),
        ("vazio", "mae", None),
    ]:
        casos.append((grupo + "_" + chave, esperado))

    casos.append(("erro_na_janela_sem_incremento", 1))

    rows = []
    obtidos = {}
    for caso, esperado in casos:
        if caso == "total":
            real = z["audit"]["total"]
        elif caso in {"rejeitados", "sem_11_notas", "sem_data", "futuros", "elegiveis"}:
            real = z["audit"][caso]
        elif caso.startswith("componentes_peso_"):
            real = z["T" + caso.rsplit("_", 1)[1]]
        elif caso.startswith("plano_") or caso.startswith("misto_") or caso.startswith("vazio_"):
            grupo, chave = caso.split("_", 1)
            real = z[grupo][chave]
        elif caso == "erro_na_janela_sem_incremento":
            real = z["misto"]["folds"][0]["erro"]
        else:
            real = z[caso]
        ok = _mesmo(real, esperado)
        if not ok:
            raise AssertionError(f"{caso}: obtido {real!r}, esperado {esperado!r}")
        obtidos[caso] = real
        rows.append(
            {
                "motor": "publico",
                "caso": caso,
                "esperado": json.dumps(esperado, ensure_ascii=False),
                "obtido": json.dumps(real, ensure_ascii=False),
                "ok": ok,
            }
        )

    # Confronta os mesmos casos com a tabela arquivada, sem depender do texto
    # exato das colunas antigas.
    arquivo = RESULTADOS / "unitarios.csv"
    if arquivo.exists():
        arquivados = [r for r in read_csv(arquivo) if r["motor"] == "publico"]
        if len(arquivados) != len(rows):
            raise AssertionError(
                f"unitarios.csv: {len(arquivados)} casos públicos; reexecutados {len(rows)}"
            )
        for a in arquivados:
            caso = a["caso"]
            if caso not in obtidos:
                raise AssertionError(f"caso arquivado ausente na reexecução: {caso}")
            esperado = None
            if a["esperado"]:
                try:
                    esperado = json.loads(a["esperado"])
                except json.JSONDecodeError:
                    esperado = ast.literal_eval(a["esperado"])
            if not _mesmo(obtidos[caso], esperado, tol=1e-9):
                raise AssertionError(
                    f"unitarios.csv/{caso}: reexecução {obtidos[caso]!r} != arquivo {esperado!r}"
                )
            if a["ok"].strip().lower() not in {"true", "1"}:
                raise AssertionError(f"unitarios.csv/{caso}: registro arquivado como falha")

    write_csv(REEXEC / "unitarios_publico.csv", rows)
    print(f"testes PHP: {len(rows)} casos públicos conferidos")
    return rows


# ---------------------------------------------------------------------------
# Reprodução independente dos modelos em Python
# ---------------------------------------------------------------------------

def _serie(rows: list[dict], chave: str):
    anos = np.array([r["ano"] for r in rows], int)
    if chave == "quadratica":
        pesos = np.array([r["peso"] for r in rows], float)
    elif chave == "contagem":
        pesos = np.ones(len(rows))
    else:
        raise ValueError(chave)

    def k(ano: int) -> float:
        return float(pesos[anos <= ano].sum())

    return k


def inversa(modelo: str, assintota: float, z):
    z = np.clip(z, -100, 100)
    if modelo == "logistico":
        return assintota / (1 + np.exp(-z))
    return assintota * np.exp(-np.exp(z))


def ajustar(k, corte: int, modelo: str) -> dict:
    xs = np.arange(-250, 1, 25, dtype=float)
    ys = np.array([k(corte + x) for x in xs])
    base = k(corte)
    if not (min(ys) > 0 and len(np.unique(np.round(ys, 5))) >= 5):
        raise AssertionError(f"ajuste inválido em {corte}/{modelo}")

    melhor = None
    admissiveis = 0
    for multiplo in [1.05, 1.1, 1.2, 1.4, 1.7, 2.1, 2.8, 4, 6, 10, 20, 40]:
        assintota = base * multiplo
        q = ys / assintota
        if not (min(q) > 0 and max(q) < 1):
            raise AssertionError(f"assíntota inválida em {corte}/{modelo}")
        z = np.log(q / (1 - q)) if modelo == "logistico" else np.log(-np.log(q))
        declive, intercepto = np.linalg.lstsq(
            np.stack([xs, np.ones(len(xs))], axis=1), z, rcond=None
        )[0]
        if (modelo == "logistico" and declive <= 0) or (modelo == "gompertz" and declive >= 0):
            continue
        admissiveis += 1
        estimado = inversa(modelo, assintota, declive * xs + intercepto)
        sse = float(((ys - estimado) ** 2).sum())
        if melhor is None or sse < melhor[0]:
            melhor = (sse, multiplo, assintota, declive, intercepto)
    if melhor is None:
        raise AssertionError(f"nenhum ajuste admissível em {corte}/{modelo}")
    return dict(
        zip(
            ["sse", "multiplo", "assintota", "declive", "intercepto"],
            melhor,
        ),
        admissiveis=admissiveis,
    )


def projetar(k, corte: int, h: int, modelo: str, saturacao: dict):
    atual = k(corte)
    anterior50 = k(corte - 50)
    anterior100 = k(corte - 100)
    if not (anterior100 > 0 and atual >= anterior50 >= anterior100):
        raise AssertionError(f"histórico insuficiente em {corte}/{modelo}")

    taxa50 = (atual - anterior50) / 50
    taxa100 = (atual - anterior100) / 100
    exp50 = atual * np.exp(min(80, h * np.log(atual / anterior50) / 50))
    exp100 = atual * np.exp(min(80, h * np.log(atual / anterior100) / 100))
    aceleracao = (taxa50 - (anterior50 - anterior100) / 50) / 50
    tempo = min(h, max(0, -taxa50 / aceleracao)) if aceleracao < 0 else h

    diretos = {
        "sem_avanco": atual,
        "linear50": atual + h * taxa50,
        "linear100": atual + h * taxa100,
        "exponencial50": exp50,
        "exponencial100": exp100,
        "aceleracao": atual + max(0, taxa50 * tempo + aceleracao * tempo**2 / 2),
        "mediana": np.median([atual + h * taxa50, atual + h * taxa100, exp50]),
        "amortecida": atual + taxa50 * sum(0.5 ** (i / 50) for i in range(h)),
    }
    if modelo in diretos:
        return float(diretos[modelo] - atual)
    if modelo in saturacao:
        d = saturacao[modelo]
        return float(
            max(0, inversa(modelo, d["assintota"], d["declive"] * h + d["intercepto"]) - atual)
        )
    if modelo != "impeto":
        raise ValueError(modelo)

    niveis = np.array([k(ano) for ano in range(corte - 200, corte + 1, 20)])
    x = niveis[:-1]
    v = np.diff(niveis) / 20
    if not (len(x) >= 6 and min(x) > 0 and np.ptp(np.log(x)) >= 0.2):
        raise AssertionError(f"ímpeto inválido em {corte}")

    escala = x.mean()
    melhor = None
    for beta in np.arange(-10, 26) / 10:
        q = (x / escala) ** beta
        if q @ q < 1e-15:
            continue
        alpha = max(0, q @ v / (q @ q))
        sse = float(((v - alpha * q) ** 2).sum())
        if melhor is None or sse < melhor[0]:
            melhor = (sse, alpha, beta)
    if melhor is None:
        return None
    _, alpha, beta = melhor
    y = atual
    for _ in range(2 * h):
        dy = alpha / 2 * (max(y, 1e-12) / escala) ** beta
        if dy < 0 or not np.isfinite(dy) or y + dy > 1e15:
            return None
        y += dy
    return float(y - atual)


def verificar_modelos() -> dict:
    arquivo_modelos = RESULTADOS / "modelos.csv"
    arquivo_conferencia = RESULTADOS / "conferencia_previsoes.csv"
    arquivo_ajustes = RESULTADOS / "ajustes_saturacao.csv"
    arquivo_ausentes = RESULTADOS / "sem_previsao.csv"
    for p in (arquivo_modelos, arquivo_conferencia, arquivo_ajustes, arquivo_ausentes):
        if not p.exists():
            raise FileNotFoundError(p)

    modelos_arq = {
        (r["versao"], r["serie"], r["modelo"], int(r["h"])): r
        for r in read_csv(arquivo_modelos)
    }
    conferencia_arq = {
        (r["versao"], r["serie"], r["modelo"], int(r["h"]), int(r["corte"])): r
        for r in read_csv(arquivo_conferencia)
    }
    ajustes_arq = {
        (r["versao"], r["serie"], int(r["corte"]), r["modelo"]): r
        for r in read_csv(arquivo_ajustes)
    }
    ausentes_arq = {
        (r["versao"], r["serie"], r["modelo"], int(r["corte"]), int(r["h"]))
        for r in read_csv(arquivo_ausentes)
    }

    agregados = []
    ajustes = []
    conferencia = []
    ausentes = set()

    for base in ("B", "A"):
        rows = elegiveis(load_base(base))
        for serie in ("quadratica", "contagem"):
            k = _serie(rows, serie)
            saturacao = {}
            for corte in range(1700, 2001, 25):
                saturacao[corte] = {}
                for modelo in ("logistico", "gompertz"):
                    par = ajustar(k, corte, modelo)
                    saturacao[corte][modelo] = par
                    item = {
                        "versao": base,
                        "serie": serie,
                        "corte": corte,
                        "modelo": modelo,
                        "K": k(corte),
                        **par,
                    }
                    a = ajustes_arq[(base, serie, corte, modelo)]
                    for campo in ("K", "sse", "multiplo", "assintota", "declive", "intercepto"):
                        assert_close(float(a[campo]), item[campo], TOL, f"ajuste {base}/{serie}/{corte}/{modelo}/{campo}")
                    if int(a["admissiveis"]) != item["admissiveis"]:
                        raise AssertionError(f"ajuste {base}/{serie}/{corte}/{modelo}: admissíveis")
                    ajustes.append(item)

            for modelo in MODELOS:
                for h in HORIZONTES:
                    erros = []
                    observados = []
                    diferencas = []
                    chave_agregado = (base, serie, modelo, h)
                    if chave_agregado not in modelos_arq:
                        raise AssertionError(f"modelos.csv sem {chave_agregado}")
                    a = modelos_arq[chave_agregado]
                    for corte in range(1700, 2027 - h, 25):
                        previsto = projetar(k, corte, h, modelo, saturacao[corte])
                        alvo = k(corte + h) - k(corte)
                        if previsto is None:
                            if (base, serie, modelo, corte, h) not in ausentes_arq:
                                raise AssertionError(
                                    f"previsão ausente não registrada: {base}/{serie}/{modelo}/{corte}/{h}"
                                )
                            ausentes.add((base, serie, modelo, corte, h))
                            continue
                        chave = (base, serie, modelo, h, corte)
                        if chave not in conferencia_arq:
                            raise AssertionError(f"conferencia_previsoes.csv sem {chave}")
                        c = conferencia_arq[chave]
                        assert_close(float(c["observado"]), alvo, TOL, f"observado {chave}")
                        assert_close(float(c["python"]), previsto, TOL, f"python {chave}")
                        diferenca = abs(float(c["php"]) - previsto)
                        assert_close(float(c["diferenca_abs"]), diferenca, TOL, f"diferença {chave}")
                        erros.append(previsto - alvo)
                        observados.append(alvo)
                        diferencas.append(diferenca)
                        conferencia.append(
                            {
                                "versao": base,
                                "serie": serie,
                                "modelo": modelo,
                                "h": h,
                                "corte": corte,
                                "observado": alvo,
                                "php": float(c["php"]),
                                "python": previsto,
                                "diferenca_abs": diferenca,
                            }
                        )

                    if int(a["n"]) != len(erros):
                        raise AssertionError(f"modelos.csv/{chave_agregado}: n diferente")
                    wape = 100 * sum(abs(x) for x in erros) / sum(observados)
                    mae = float(np.mean(np.abs(erros)))
                    vies = float(np.mean(erros))
                    for campo, valor in (("WAPE", wape), ("MAE", mae), ("vies", vies)):
                        assert_close(float(a[campo]), valor, TOL, f"modelos {chave_agregado}/{campo}")
                    agregados.append(
                        {
                            "versao": base,
                            "serie": serie,
                            "modelo": modelo,
                            "h": h,
                            "n": len(erros),
                            "WAPE": wape,
                            "MAE": mae,
                            "vies": vies,
                            "maior_diferenca": max(diferencas) if diferencas else None,
                            "subestimacoes": sum(x < 0 for x in erros),
                        }
                    )

    if ausentes != ausentes_arq:
        raise AssertionError(f"casos ausentes divergentes: {ausentes ^ ausentes_arq}")
    if len(agregados) != 176 or len(conferencia) != 2109 or len(ajustes) != 104:
        raise AssertionError(
            f"contagens inesperadas: {len(agregados)} agregados, "
            f"{len(conferencia)} previsões, {len(ajustes)} ajustes"
        )

    write_csv(REEXEC / "modelos.csv", agregados)
    write_csv(REEXEC / "ajustes_saturacao.csv", ajustes)
    write_csv(REEXEC / "conferencia_previsoes.csv", conferencia)
    write_csv(REEXEC / "sem_previsao.csv", [
        {"versao": v, "serie": s, "modelo": m, "corte": c, "h": h, "motivo": "limite de integração"}
        for v, s, m, c, h in sorted(ausentes)
    ])
    print(
        f"modelos: {len(agregados)} agregados, {len(ajustes)} ajustes, "
        f"{len(conferencia)} previsões e {len(ausentes)} ausências conferidas"
    )
    return {
        "agregados": len(agregados),
        "ajustes": len(ajustes),
        "conferencia": len(conferencia),
        "ausentes": len(ausentes),
    }


def main() -> dict:
    testes()
    return verificar_modelos()


if __name__ == "__main__":
    main()

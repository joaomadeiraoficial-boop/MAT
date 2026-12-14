"""Conferência adicional após executar.py. Sem acesso a banco, rede ou IA."""
import json
import math
import subprocess
from pathlib import Path
from comum import (CODES, REPO, RESULTADOS, REEXEC, load_base, read_csv, write_csv,
                   assert_close, php_binary, k_series)


def exigir(cond, msg):
    if not cond:
        raise ValueError(msg)


def peso(notas, nome):
    retirado = nome.removeprefix("sem_") if nome.startswith("sem_") else ""
    def soma(inicio, fim):
        v = [notas[c] for c in CODES[inicio:fim] if c != retirado]
        return sum(v) / (3 * len(v))
    u = (1 + 9 * soma(0, 4)) / 10
    c = soma(4, 8)
    bonus = {"sem_F": 0, "bonus0.25": .25, "bonus0.75": .75}.get(nome, .5)
    f = 1 + bonus * soma(8, 11)
    if nome == "media":
        return (u + c + f / 1.5) / 3
    if nome == "geometrica":
        return (u * c * f / 1.5) ** (1 / 3)
    if nome == "contagem":
        return 1.
    p = {"p1.5": 1.5, "p3": 3, "linear": 1}.get(nome, 2)
    return u ** p * (1 if nome == "sem_C" else c) * f


def medir(amostra):
    def k(t):
        return math.fsum(r["peso"] for r in amostra if r["ano"] <= t)
    obs, erros = [], []
    for c in range(1700, 1976, 25):
        anterior, atual, alvo = k(c - 50), k(c), k(c + 50)
        exigir(anterior > 0, "histórico insuficiente")
        real = alvo - atual
        estimado = atual * math.expm1(min(80, math.log(atual / anterior)))
        obs.append(real)
        erros.append(abs(estimado - real))
    z = k_series(amostra)
    return {"n": len(amostra), **z, "WAPE": 100 * sum(erros) / sum(obs)}


def conferir_exportacoes():
    dados = {}
    for b, nome in (("A", "base_A"), ("B", "catalogo_ampliado")):
        j = json.loads((REPO / "reproducao" / (nome + ".json")).read_text(encoding="utf-8-sig"))
        dados[b] = d = {r["id"]: r for r in load_base(b)}
        exigir(set(d) == {r["id_extracao"] for r in j["candidatos"]} and len(d) == len(j["candidatos"]), b)
        vistos = set()
        for r in j["criterios"]:
            i, cod = r["id_extracao"], r["codigo"]
            exigir((i, cod) not in vistos and d[i]["notas"][cod] == r["nota"], "notas " + b)
            vistos.add((i, cod))
        exigir(len(vistos) == 11 * len(d), "rubricas " + b)
        for r in j["candidatos"]:
            x = d[r["id_extracao"]]
            exigir(all(x[a] == r[a] for a in ("ano_original", "ano_validado", "homologado")), "datas " + b)
            exigir(x["estado"] == r["estado_revisao_humana"], "estado " + b)
            if b == "B":
                exigir(all(x[a] == r[a] for a in ("provisorio", "evidencia_insuficiente", "elegivel", "aprovado")), "indicador B")
    a, b = dados["A"], dados["B"]
    exigir(a.keys() <= b.keys(), "IDs ausentes")
    for i, r in a.items():
        exigir(all(r[k] == b[i][k] for k in ("ano_original", "ano_validado", "ano", "notas", "peso", "elegivel")), "mudança em comum")
    exigir(sum(r["aprovado"] != b[i]["aprovado"] for i, r in a.items()) == 7, "aprovação")
    novos = [r for i, r in b.items() if i not in a and r["elegivel"]]
    exigir(len(novos) == 625, "ampliação")
    for inicio in (1900, 1950):
        p = [r["peso"] for r in novos if inicio < r["ano"] <= inicio + 50]
        print(inicio + 1, inicio + 50, len(p), math.fsum(p), math.fsum(p) / len(p))
    return dados


def exportar_indicadores(dados):
    """Gera uma projeção numérica por versão. Não altera os JSON de origem."""
    for b, registros in dados.items():
        campos = ("id", "ano", "elegivel", "aprovado", "homologado",
                  "provisorio", "evidencia_insuficiente", "peso")
        linhas = [{campo: r[campo] for campo in campos} for r in registros.values()]
        arquivo = REEXEC / f"indicadores_{b}.csv"
        write_csv(arquivo, linhas)
        retorno = read_csv(arquivo)
        exigir(len(retorno) == len(linhas), "exportação incompleta em " + b)
        for linha, original in zip(retorno, linhas, strict=True):
            exigir(linha == {k: "" if v is None else str(v) for k, v in original.items()},
                   "indicadores alterados na exportação de " + b)


def cenarios(dados):
    saida = []
    for arq in read_csv(RESULTADOS / "ponderacoes.csv"):
        b, nome = arq["base"], arq["cenario"]
        amostra = [{"ano": r["ano"], "peso": peso(r["notas"], nome)}
                   for r in dados[b].values() if r["elegivel"]
                   and not (nome == "sem_provisorias" and r["provisorio"])
                   and not (nome == "sem_sem_evidencia" and r["evidencia_insuficiente"])]
        z = medir(amostra)
        for k, v in z.items():
            assert_close(v, float(arq.get(k, arq.get(k.lower()))), 1e-8, f"{b}/{nome}/{k}")
        saida.append({"base": b, "cenario": nome, **z})
    exigir(len({(r["base"], r["cenario"]) for r in saida}) == 48, "cenários")
    write_csv(REEXEC / "ponderacoes.csv", saida)
    print("48 combinações de versão e cenário conferidas")


def previsoes(dados):
    php = php_binary()
    exigir(php, "PHP CLI necessário")
    calc = json.loads(subprocess.check_output([php, str(Path(__file__).with_name("recalcular.php"))]))
    def chave(r):
        return r["versao"], r["serie"], r["modelo"], int(r["h"])
    detalhado = {chave(r) + (int(r["corte"]),): r for r in read_csv(REEXEC / "conferencia_previsoes.csv")}
    ag = {chave(r): r for r in read_csv(REEXEC / "modelos.csv")}
    exigir(len(detalhado) == 2109 and len(ag) == 176, "contagens")
    maior = 0
    for b, x in calc.items():
        exigir((x["provisorios_motor"], x["alertas"], x["homologados"]) == (556, 265, 0),
               "provisoriedade, alerta ou homologação em " + b)
        esperado = {i: [v["provisorio"], v["evidencia_insuficiente"]]
                    for i, v in dados[b].items() if v["elegivel"]}
        exigir(x["indicadores"] == esperado, "indicadores por ID em " + b)
        print(b, "elegíveis com notas provisórias e alertas", x["provisorios_motor"], x["alertas"])
        for nome in ("quadratica", "sem_provisorias"):
            linha = x["recortes"][nome]
            arq = next(v for v in read_csv(RESULTADOS / "ponderacoes.csv")
                       if v["base"] == b and v["cenario"] == nome)
            for campo in ("n", "K2026", "WAPE"):
                assert_close(linha[campo], float(arq[campo]), 1e-8, f"{b}/{nome}/{campo}")
            print(b, nome, linha)
        for s, modelos in x["series"].items():
            for m, horizontes in modelos.items():
                for h, resultado in horizontes.items():
                    key = b, s, m, int(h)
                    linha = ag.pop(key)
                    for k, col in (("wape","WAPE"), ("mae","MAE"), ("bias","vies"), ("n","n")):
                        assert_close(resultado[k], float(linha[col]), 1e-8, str(key))
                    for f in resultado["folds"]:
                        r = detalhado.pop(key + (f["corte"],))
                        assert_close(f["crescimento_real"], float(r["observado"]), 1e-8, "alvo")
                        for k in ("php", "python"):
                            dif = abs(f["crescimento_previsto"] - float(r[k]))
                            assert_close(dif, 0., 1e-8, str(key))
                            maior = max(maior, dif)
    exigir(not ag and not detalhado, "previsões faltantes")
    print("PHP x Python e arquivo PHP: 2109 previsões, 176 agregados. Maior desvio nas previsões", maior)



def conferir_contagem(dados):
    previsoes = {(r["versao"], r["modelo"], r["h"], r["corte"], r["serie"]): r
                 for r in read_csv(REEXEC / "conferencia_previsoes.csv")}
    pares = {(a,b,c,d) for a,b,c,d,s in previsoes
             if (a,b,c,d,"contagem") in previsoes and (a,b,c,d,"quadratica") in previsoes}
    exigir(len(pares) == 1053, "cortes em comum")
    for r in read_csv(RESULTADOS / "mesmo_alvo_cortes.csv"):
        chave = (r["versao"], r["modelo"], r["h"], r["corte"])
        pares.remove(chave)
        k = previsoes[chave + ("quadratica",)]
        n = previsoes[chave + ("contagem",)]
        pesos = [x["peso"] for x in dados[r["versao"]].values()
                 if x["elegivel"] and x["ano"] <= int(r["corte"])]
        media = math.fsum(pesos) / len(pesos)
        previsto = float(n["python"]) * media
        observado = float(k["observado"])
        direta = float(k["python"])
        for campo, valor in dict(K_corte=math.fsum(pesos), N_corte=len(pesos),
                                 peso_medio=media, prev_K=direta, obs_K=observado,
                                 prev_N_convertida=previsto, erro_abs_K=abs(direta-observado),
                                 erro_abs_conv=abs(previsto-observado)).items():
            assert_close(float(r[campo]), valor, 1e-8, str(chave))
    exigir(not pares, "faltam pares")
    print("1053 cortes comuns conferidos com as duas séries recalculadas")

if __name__ == "__main__":
    dados = conferir_exportacoes()
    cenarios(dados)
    conferir_contagem(dados)
    previsoes(dados)
    exportar_indicadores(dados)

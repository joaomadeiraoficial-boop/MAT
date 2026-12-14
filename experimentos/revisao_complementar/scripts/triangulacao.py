"""Conferências numéricas da triangulação. O juízo documental exige leitura humana."""
from comum import REEXEC as RAW, registros_com_pagina
from math import fsum
import csv

# A classificação é dirigida e documentada em documentacao/TRIANGULACAO.md.
# Cada chave contém IDs do mesmo evento, ano usado no MAT, páginas impressas,
# natureza do vínculo na página indicada e resultado da checagem externa da data.
CASOS = {
    "Uruk": (["00471"], -3200, [47], "contexto", "aproximada_compativel"),
    "Via Ápia": (["00474"], -312, [89], "contexto", "compativel"),
    "Su Song": (["00517"], 1090, [135], "evento", "divergente"),
    "Opticks": (["00159","00222","90127"], 1704, [263,297,263], "evento", "compativel"),
    "Wright": (["00318","00321","90164"], 1903, [347,349,349], "evento", "compativel"),
    "Penicilina": (["00408"], 2002, [399], "evento", "divergente"),
    "LIGO": (["90368"], 2015, [374], "contexto", "compativel"),
}
def main():
    RAW.mkdir(exist_ok=True)
    registros = registros_com_pagina()
    with (RAW/"triangulacao.csv").open("w",encoding="utf-8-sig",newline="") as f, \
         (RAW/"duplicacoes_dirigidas.csv").open("w",encoding="utf-8-sig",newline="") as g:
        w, v = csv.writer(f), csv.writer(g)
        w.writerow(["base","evento","id","ano_mat","pagina_impressa","peso","vinculo","data_externa","manter_menor_id"])
        v.writerow(["base","ano","K_original","excesso_Opticks","excesso_Wright","K_menor_id","reducao_total"])
        for base in "AB":
            reg = {r["id"]:r for r in registros if r["base"] == base}
            remover = {"Opticks": [], "Wright": []}
            for evento,(ids,ano,paginas,vinculo,resultado) in CASOS.items():
                if base=="A" and evento=="LIGO":
                    assert "MCD-90368" not in reg
                    continue
                for idx, (ref,pag) in enumerate(zip(ids,paginas,strict=True)):
                    id_ = "MCD-"+ref
                    r = reg[id_]
                    assert int(r["ano"])==ano and int(r["pagina_livro"])==pag
                    w.writerow([base,evento,id_,ano,pag,r["peso"],vinculo,resultado,int(idx==0)])
                    if idx:
                        remover[evento].append(id_)
            omitidos = sum(remover.values(),[])
            assert len(set(omitidos))==4
            for corte in [1900,1950,2000,2026]:
                elegiveis = {k:float(r["peso"]) for k,r in reg.items() if int(r["ano"])<=corte}
                orig = fsum(elegiveis.values())
                reduzido = fsum(p for k,p in elegiveis.items() if k not in omitidos)
                perdas = [fsum(elegiveis.get(k,0) for k in ids) for ids in remover.values()]
                assert abs(orig-reduzido-fsum(perdas))<1e-10
                v.writerow([base,corte,orig,*perdas,reduzido,fsum(perdas)])
    print("Sete episódios documentados. Somente as cópias em memória receberam o filtro de duplicação.")


if __name__ == "__main__":
    main()

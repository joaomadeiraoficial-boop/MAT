"""Cobertura editorial e contraste com os totais anuais do USPTO.

As contagens de menções foram arquivadas na revisão. A execução não requer o livro.
"""
import csv
from bisect import bisect_right
from math import fsum
from statistics import correlation
from comum import DADOS as EXP, REEXEC as RAW, registros_com_pagina

# Paginação impressa do sumário (pp. v e vi) da 2ª edição.
PARTES = [(1, 2, "Introdução"), (3, 96, "I"), (97, 174, "II"),
          (175, 274, "III"), (275, 436, "IV"), (437, 440, "Conclusão")]
ERAS = ["Pré-história", "Antiguidade", "Idade Média", "Moderna",
        "Industrial", "Digital", "Contemporânea"]
LIMITES = [-3500, 476, 1453, 1789, 1945, 2000]
# Cobertura por menções de 4 dígitos, exclusivamente para as janelas centrais.
JANELAS = [(1901, 1950), (1951, 2000)]
def ler(path):
    with path.open("r", encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def gravar(path, campos, linhas):
    with path.open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(campos.split())
        w.writerows(linhas)


def deltas(xs):
    return [y-x for x,y in zip(xs, xs[1:])]


def patentes(elegiveis):
    # 58 totais anuais de utility patent grants, todas as origens, por ano de concessão.
    # Cópias e coluna da tabela de entrada documentadas em documentacao/COBERTURA.md.
    serie = ler(EXP/"uspto_1963_2020.csv")
    anos = [int(l["ano"]) for l in serie]
    pat = [int(l["concessoes_utility_patents_todas_origens"]) for l in serie]
    assert anos == list(range(1963, 2021)) and sum(pat) == 7758382
    linhas, rho = [], []
    for b,regs in elegiveis.items():
        q = [[w for t,p,w,i in regs if t==a] for a in anos]
        pesos = [fsum(r) for r in q]
        contagens = list(map(len, q))
        linhas.extend((b,*r) for r in zip(anos,pat,contagens,pesos))
        for fim in (2020,2006,2000):
            n = anos.index(fim)+1
            for nome,vs in [("delta_K",pesos),("marcos",contagens)]:
                for modo, op in [("fluxos",list),("primeiras_diferencas",deltas)]:
                    xs,ys = op(pat[:n]), op(vs[:n])
                    rho.append((b,1963,fim,nome,modo,len(xs),correlation(xs,ys)))
    gravar(RAW/"patentes_anual.csv","base ano concessoes_utility_patents_todas_origens marcos delta_K",linhas)
    gravar(RAW/"patentes_correlacoes.csv","base inicio_serie fim_serie variavel tratamento pares pearson",rho)


def cobertura(elegiveis):
    paginas = ler(EXP/"mencoes_paginas.csv")
    assert [int(z["pagina_impressa"]) for z in paginas] == list(range(1,441))
    brancas = {int(z["pagina_impressa"]) for z in paginas if int(z["branco"])}
    anacronicos, partes, eras, janelas, alertas = [],[],[],[],[]
    for b,regs in elegiveis.items():
        for t,p,w,i in regs:
            if t>2006 and p:
                anacronicos.append((b,i,t,p,w))
            if p in brancas:
                alertas.append((b,i,t,p,w))
        for a,z,nome in PARTES:
            m = [r for r in regs if a<=r[1]<=z]
            np = z-a+1
            partes.append((b,nome,a,z,np,len({p for t,p,w,i in m}),len(m),len(m)/np,
                           fsum(w for t,p,w,i in m),sum(t>2006 for t,p,w,i in m)))
        for e,nome in enumerate(ERAS):
            m = [r for r in regs if bisect_right(LIMITES,r[0])==e]
            pag = [p for t,p,w,i in m if p]
            np = len(set(pag))
            duracao = None if e==0 else (LIMITES+[2027])[e]-LIMITES[e-1]-(1 if e==1 else 0)
            eras.append((b,nome,len(m),duracao,len(m)/duracao if duracao else None,
                         len(pag),np,len(pag)/np if np else None,
                         sum(t>2006 and bool(p) for t,p,w,i in m)))
        for a,z in JANELAS:
            m = [r for r in regs if a<=r[0]<=z]
            pag = [p for t,p,w,i in m if p]
            refs = {int(l["pagina_impressa"]):int(l[f"mencoes_{a}_{z}"]) for l in paginas}
            n = sum(c>0 for c in refs.values())
            dk=fsum(r[2] for r in m)
            janelas.append((b,a,z,len(m),dk,len(pag),len(set(pag)),sum(refs.values()),n,
                            len(m)/n,dk/n,dk/sum(refs.values()),len(pag)/n,fsum(w for t,p,w,i in m if p)/n,
                            sum(refs[p]>0 for p in pag)))
        assert sum(l[6] for l in partes if l[0]==b)==sum(bool(p) for t,p,w,i in regs)
        assert sum(l[2] for l in eras if l[0]==b)==len(regs)
    gravar(RAW/"obra_partes.csv","base parte inicio fim extensao paginas_citadas com_pagina por_pagina soma_pesos pos_2006",partes)
    gravar(RAW/"obra_eras.csv","base era elegiveis anos elegiveis_ano com_pagina paginas_citadas por_pagina_citada pos_2006_com_pagina",eras)
    gravar(RAW/"obra_janelas.csv",
           "base de ate elegiveis delta_K com_pagina paginas_citadas mencoes paginas_com_mencao "
           "elegiveis_por_pagina_mencao delta_K_por_pagina_mencao delta_K_por_mencao com_pagina_por_pagina_mencao "
           "delta_K_com_pagina_por_pagina_mencao registros_cuja_pagina_menciona_intervalo",janelas)
    gravar(RAW/"obra_apos_2006.csv","base id ano pagina peso",anacronicos)
    gravar(RAW/"obra_paginas_em_branco.csv","base id ano pagina peso",alertas)
    print("Citações posteriores à publicação",len(anacronicos),"Citações em páginas em branco",len(alertas))


def main():
    RAW.mkdir(exist_ok=True)
    registros = {"A": [], "B": []}
    for r in registros_com_pagina():
        registros[r["base"]].append((r["ano"], r["pagina_livro"], r["peso"], r["id"]))
    patentes(registros)
    cobertura(registros)


if __name__ == "__main__":
    main()

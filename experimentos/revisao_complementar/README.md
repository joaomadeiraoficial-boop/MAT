# Índice Têmporis — revisão complementar (13/12/2026)

Consulte os [resultados conferidos](VERIFICACAO_PUBLICA.md) e as [instruções de reprodução](../../reproducao/INSTRUCOES.md).

O **Índice Têmporis** é o objeto central: um estoque catalogado e ponderado de
marcos tecnológicos, `K(t)`. O **MAT** operacionaliza a metodologia com 11
rubricas, curadoria e modelos de previsão. Este pacote complementa a segunda
revisão pública com dados numéricos reduzidos, scripts e verificações
independentes.

A reprodução aqui é **matemática**, não validação histórica. Ela confere
contagens, fórmulas, pesos, acumulados, sensibilidades e previsões. Não
confirma a existência, a data ou a importância dos marcos; não homologa notas;
não autentica a concordância entre IA e autor.

## 1. Bases e contagens

| Base | Data | Candidatos | Elegíveis | Aprovados | Provisórios | Evidência insuficiente | Homologados |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| A | 07/11/2026 | 800 | 667 | 543 | 556 | 265 | 0 |
| B | 12/12/2026 | 1.538 | 1.292 | 1.140 | 556 | 265 | 0 |

`APROVADO` é status administrativo, não homologação. Nenhum registro está
homologado. As bases não são intercambiáveis. B é continuidade da mesma
metodologia, com 738 candidatos novos em relação a A, dos quais 625 elegíveis.

### Correção da exportação de B

O JSON público original de B perdeu o indicador de provisoriedade
(`notas_provisorias = 0`). A revisão recuperou `provisorio` e
`evidencia_insuficiente` **por identificador** de uma exportação histórica
privada de 12/12/2026, sem inferi-los das notas. O catálogo público recebeu os
booleanos e os metadados da correção; `resultados/json_publico.csv` preserva o
registro do estado anterior. A validação está em
[`resultados/validacao_exportacao.csv`](resultados/validacao_exportacao.csv).

## 2. O que foi reexecutado

- Contagens e elegibilidade de A e B; recálculo dos pesos dos 1.959 elegíveis.
- Tabela cruzada de 64 combinações de elegibilidade, aprovação, homologação,
  provisório e evidência insuficiente.
- Acumulados e taxas de A e B; subconjunto de B sem provisórios: **736**
  elegíveis, `K(1950) ≈ 205,27829`, `K(2000) ≈ 374,29669`,
  `K(2026) ≈ 405,52578`.
- Sensibilidade da persistência (vigente, nota fixa 2 e retirada com reescala).
- Confiabilidade por período, bootstrap circular em blocos e intervalos.
- Comparação contagem × ponderação em 1.053 cortes e 88 agregados.
- Decomposição da ampliação: 738 novos, 625 elegíveis; efeito quantidade
  `1,85536` e efeito peso médio `−0,15035`.
- Onze modelos de previsão, 176 agregados, 104 ajustes de saturação, 2.109
  previsões válidas e 3 casos sem previsão.
- 34 casos sintéticos do motor PHP público e 69 registros unitários arquivados.

Resultados principais: no horizonte de 50 anos, o exponencial de 50 anos obtém
WAPE de **31,127%** em A e **29,157%** em B; a aceleração local obtém
**26,025%** em A. Não há superioridade universal demonstrada.

## 3. Estrutura

| Caminho | Conteúdo |
| --- | --- |
| `README.md` | este documento |
| `AMBIENTE.md` | versões, instalação isolada e execução |
| `VERIFICACAO_PUBLICA.md` | entradas, testes, resultados, divergências e limites |
| `dados/base_a.json`, `dados/base_b.json` | dados reduzidos, sem texto |
| `dados/PROVENIENCIA.json` | origem, hashes e regras |
| `scripts/comum.py` | fórmulas e utilitários |
| `scripts/cobertura.py` e `scripts/triangulacao.py` | Cobertura editorial, patentes e sete episódios documentados |
| `scripts/conferencia_final.py` e `scripts/recalcular.php` | Recortes por indicador, previsões e conferência independente |
| `scripts/catalogo.py` | contagens, tabela cruzada e validação da exportação |
| `scripts/sensibilidade.py` | persistência, confiabilidade, bootstrap, contagem e decomposição |
| `scripts/modelos.py` | modelos em Python e ponte com o motor PHP |
| `scripts/testes.php` | 34 casos sintéticos do motor público |
| `scripts/verificar.py` | 178 controles no clone completo, privacidade e links |
| `scripts/manifesto.py` | geração e conferência SHA-256 |
| `executar.py` | execução completa |
| `resultados/` | tabelas arquivadas da revisão |
| `TABELA_CRUZADA_CURADORIA.csv` | 32 combinações por versão, 64 ao todo |
| `SENSIBILIDADE_PERSISTENCIA.csv` | três cenários por base |
| `COMPARACAO_CONTAGEM.csv` | 88 comparações de contagem |
| `INCERTEZA_JANELAS.md` | janelas, bootstrap e limites |
| `VERIFICACAO_MODELOS.md` | conferência dos modelos |
| `TESTES_UNITARIOS.md` | casos sintéticos e limites |
| `MANIFESTO_SHA256.txt` | hashes do pacote |

As saídas de reexecução vão para `reexecucao/`, que é um artefato local,
excluído do manifesto e do versionamento.

## 4. Como executar

A partir da raiz do repositório:

```powershell
python -m venv .venv-revisao
.\.venv-revisao\Scripts\Activate.ps1
python -m pip install -r experimentos\revisao_complementar\requirements.txt
python experimentos/revisao_complementar/scripts/manifesto.py --publicacao
python experimentos/revisao_complementar/executar.py
python experimentos/revisao_complementar/scripts/conferencia_final.py
```

A rotina principal termina com `178 controles, 0 falhas`. Sem PHP, execute apenas `executar.py --sem-php`. Os
cálculos centrais e os modelos em Python continuam, mas os 34 casos do motor
não são reexecutados. Detalhes em [`AMBIENTE.md`](AMBIENTE.md).

## 5. Admissibilidade dos motores

O motor público arquivado em `MAT_Refinado_0_1/app/TemporisFinal.php` admite um
histórico parcial no caso sintético (`parcial = 3`). A instalação local do MAT
fora do repositório pode conter uma versão mais restritiva, que recusa o mesmo
caso (`parcial = None`). A diferença é de **admissibilidade**, não de fórmula.
Os cortes históricos avaliados não mudam. O pacote usa o motor público do
repositório e registra a distinção em
[`TESTES_UNITARIOS.md`](TESTES_UNITARIOS.md) e
[`../../metodologia/MODELOS_DE_PREVISAO.md`](../../metodologia/MODELOS_DE_PREVISAO.md).

## 6. Privacidade e limites

- Não contém bancos privados, credenciais, `config.local.php`, pareceres de
  professores, respostas individualizadas de IA nem a lista privada de
  duplicatas.
- Não contém títulos, fontes textuais ou justificativas nos dados reduzidos.
  A correspondência textual com a obra historiográfica não é publicada.
- Os protocolos de IA são formalizações retrospectivas. Não há pares
  autenticados que permitam estimar a concordância IA–autor.
- A ausência de homologação é uma limitação, não um resultado neutro.
- A reprodução não verifica os documentos históricos, o banco integral nem as
  chamadas de IA.
- Os cenários de duplicação são hipóteses de sensibilidade, não exclusões
  definitivas.

## 7. Referências

- Dados públicos: [`../../reproducao/ESQUEMA_DADOS.md`](../../reproducao/ESQUEMA_DADOS.md)
  e [`../../reproducao/INSTRUCOES.md`](../../reproducao/INSTRUCOES.md).
- Verificação pública: [`VERIFICACAO_PUBLICA.md`](VERIFICACAO_PUBLICA.md).
- Reexecução geral do repositório: [`../../documentacao/VERIFICACAO.md`](../../documentacao/VERIFICACAO.md).
- Modelos: [`../../metodologia/MODELOS_DE_PREVISAO.md`](../../metodologia/MODELOS_DE_PREVISAO.md).
- Commit de referência anterior a esta publicação:
  `a49e48321cb3eae9feee4cbc3e8b4c5112f9192b`. Nenhum push ou alteração do
  GitHub remoto foi feito nesta revisão.

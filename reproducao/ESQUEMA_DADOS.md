# Esquema dos dados de reprodução

Na distribuição sanitizada, as descrições podem conter marcadores de omissão. Os nomes e os tipos de dados científicos permanecem válidos. A rotina de [conferência final](../experimentos/revisao_complementar/scripts/conferencia_final.py) exporta indicadores por ID em `reexecucao/indicadores_A.csv` e `reexecucao/indicadores_B.csv`. Os dois arquivos incluem `id`, `ano`, `elegivel`, `aprovado`, `homologado`, `provisorio`, `evidencia_insuficiente` e `peso`. Aplique primeiro o filtro de elegibilidade.

**Versão 1.0 — 13/12/2026.** Este documento descreve os JSON públicos do
repositório e os dados numéricos reduzidos usados pelo pacote
[`experimentos/revisao_complementar/`](../experimentos/revisao_complementar/README.md).
Não substitui o esquema do MySQL nem autoriza tratar os dados como homologados.

## 1. Visão geral

| Arquivo | Papel | Candidatos | Critérios | Observação |
| --- | --- | ---: | ---: | --- |
| [`base_A.json`](base_A.json) | snapshot histórico de 07/11/2026 | 800 | 8.800 | inclui textos de títulos, fontes e justificativas |
| [`catalogo_ampliado.json`](catalogo_ampliado.json) | catálogo de trabalho de 12/12/2026 | 1.538 | 16.918 | exportação enxuta; quatro booleanos acrescentados e `homologado` conferido |
| [`../experimentos/revisao_complementar/dados/base_a.json`](../experimentos/revisao_complementar/dados/base_a.json) | dados reduzidos de A | 800 | — | somente números, estados e notas |
| [`../experimentos/revisao_complementar/dados/base_b.json`](../experimentos/revisao_complementar/dados/base_b.json) | dados reduzidos de B | 1.538 | — | somente números, estados e notas |
| [`../experimentos/revisao_complementar/dados/PROVENIENCIA.json`](../experimentos/revisao_complementar/dados/PROVENIENCIA.json) | origem e regras | — | — | hashes e contagens |

Os arquivos públicos originais são preservados. A correção de B **acrescenta**
campos; não remove nem reescreve os campos anteriores.

## 2. `base_A.json`

Estrutura:

```json
{
  "_meta": {"origem": "...", "tipo": "snapshot_histórico_somente_leitura", "observacao": "..."},
  "candidatos": [
    {
      "id_extracao": "MCD-00001",
      "titulo_proposto": "...",
      "ano_original": 1991,
      "ano_validado": null,
      "estado_revisao_humana": "NAO_REVISADO",
      "homologado": 0,
      "categoria": "CONTEXTO_HISTORICO",
      "analise_historica_json": "{...}"
    }
  ],
  "criterios": [
    {"id_extracao": "MCD-00001", "codigo": "impacto_difusao", "nota": 1, "situacao": "AVALIADO", "justificativa": "..."}
  ]
}
```

Campos de `candidatos`:

| Campo | Tipo | Uso |
| --- | --- | --- |
| `id_extracao` | texto | identificador interno do catálogo; não identifica pessoa |
| `titulo_proposto` | texto | descrição do marco; não é copiado para os dados reduzidos |
| `ano_original` | inteiro ou nulo | ano declarado na triagem |
| `ano_validado` | inteiro ou nulo | ano confirmado pela curadoria |
| `estado_revisao_humana` | texto | `APROVADO`, `EM_REVISAO`, `NAO_REVISADO` ou `REJEITADO` |
| `homologado` | 0/1 | homologação independente; zero nas duas bases |
| `categoria` | texto | categoria temática |
| `analise_historica_json` | texto JSON | contém a marca `nota_minima_operacional` quando aplicável |

Campos de `criterios`: `id_extracao`, `codigo`, `nota` (1–3), `situacao`
(`AVALIADO`, `SEM_EVIDENCIA`, `NOTA_PROPOSTA`, `PROPOSTA_REVISADA` ou
`PROVISORIA_SEM_EVIDENCIA`) e `justificativa` (texto).

## 3. `catalogo_ampliado.json`

Estrutura: `_meta`, `candidatos` (1.538), `criterios` (16.918), `fontes`
(2.924) e `rodadas` (166).

Campos de `candidatos` no estado exportado:

```text
id_extracao, rodada, titulo_proposto, titulo_original, ano_original,
ano_validado, periodo_historico, categoria, situacao_identificacao,
status_avaliacao, estado_revisao_humana, homologado
```

A exportação omitiu, por tamanho, `analise_historica_json`, `pendencias_json`,
`duplicatas_json`, `observacao_metodologica`, `evidencias_json`,
`fontes_ids_json` e `o_que_falta`. Por isso o JSON público original **não
permite** recalcular `provisorio` nem `evidencia_insuficiente` de B.

### 3.1 Correção de 13/12/2026

A correção acrescentou quatro campos booleanos a cada candidato. O campo `homologado` já existia como inteiro 0/1 e foi conferido.

| Campo | Tipo | Regra |
| --- | --- | --- |
| `provisorio` | booleano | `nota_minima_operacional` em `analise_historica_json` **ou** critério com `situacao == "PROVISORIA_SEM_EVIDENCIA"` |
| `evidencia_insuficiente` | booleano | critério com `situacao == "SEM_EVIDENCIA"` **ou** `SEM_EVIDENCIA` na justificativa |
| `aprovado` | booleano | `estado_revisao_humana == "APROVADO"` |
| `elegivel` | booleano | não rejeitado, 11 notas válidas, ano calculável e ano ≤ 2026 |
| `homologado` | 0/1 | já existente e conferido, permanece zero |

Os dois primeiros foram recuperados **por identificador** de uma exportação
histórica privada de 12/12/2026, não inferidos das notas. A decisão e as
contagens estão em `_meta.correcao_exportacao` e em
[`PROVENIENCIA.json`](../experimentos/revisao_complementar/dados/PROVENIENCIA.json).

## 4. Dados reduzidos do pacote

Os dois arquivos têm a mesma estrutura:

```json
{
  "_meta": {
    "base": "A",
    "nome": "Base A",
    "data_referencia": "2026-11-07",
    "fonte_publica": "reproducao/base_A.json",
    "registros": 800,
    "campos": ["..."],
    "observacao": "..."
  },
  "candidatos": [
    {
      "id": "MCD-00001",
      "ano": 1991,
      "ano_original": 1991,
      "ano_validado": null,
      "estado": "NAO_REVISADO",
      "elegivel": true,
      "motivo_inelegibilidade": null,
      "aprovado": false,
      "homologado": false,
      "provisorio": true,
      "evidencia_insuficiente": true,
      "peso": 0.06222222222222224,
      "notas": {
        "impacto_difusao": 1,
        "impacto_magnitude": 1,
        "impacto_alcance": 1,
        "impacto_persistencia": 1,
        "conf_rastreabilidade": 1,
        "conf_independencia": 1,
        "conf_datacao": 1,
        "conf_consistencia": 1,
        "fund_pervasividade": 1,
        "fund_aprimoramento": 1,
        "fund_complementaridade": 1
      }
    }
  ]
}
```

| Campo | Tipo | Descrição |
| --- | --- | --- |
| `id` | texto | identificador interno (`MCD-#####` ou `TEMP-R##-###`) |
| `ano` | inteiro ou nulo | ano usado no cálculo: `ano_validado`, se houver; senão `ano_original` |
| `ano_original` | inteiro ou nulo | ano declarado |
| `ano_validado` | inteiro ou nulo | ano confirmado |
| `estado` | texto | estado de revisão humana |
| `elegivel` | booleano | atende às quatro condições de elegibilidade |
| `motivo_inelegibilidade` | texto ou nulo | `rejeitado`, `sem_11_notas`, `sem_data` ou `futuro` |
| `aprovado` | booleano | `estado == "APROVADO"` |
| `homologado` | booleano | sempre falso nas bases atuais |
| `provisorio` | booleano | nota mínima operacional ou critério provisório |
| `evidencia_insuficiente` | booleano | critério sem evidência suficiente |
| `peso` | número | peso vigente; nulo se inelegível |
| `notas` | objeto | as 11 notas, cada uma 1–3 ou nula |

### 4.1 Fórmula do peso

Para as 11 notas `m`:

```text
I = 1 + 9 · (m_1 + m_2 + m_3 + m_4) / 12
C = (m_5 + m_6 + m_7 + m_8) / 12
F = 1 + 0,5 · (m_9 + m_10 + m_11) / 9
w = (I / 10)² · C · F
```

O pacote recalcula `w` para todos os elegíveis e exige diferença máxima
inferior a 10⁻¹². O peso não é arredondado.

## 5. Invariantes verificadas

- 800 candidatos em A; 667 elegíveis; 543 aprovados; 556 provisórios; 265 com
  evidência insuficiente; 0 homologados.
- 1.538 candidatos em B; 1.292 elegíveis; 1.140 aprovados; 556 provisórios;
  265 com evidência insuficiente; 0 homologados.
- Em B, sem os 556 provisórios: 736 elegíveis; `K(1950) ≈ 205,27829`;
  `K(2000) ≈ 374,29669`; `K(2026) ≈ 405,52578`.
- `aprovado` é coerente com `estado`; `homologado` é sempre falso; `motivo` é
  coerente com `elegivel`; as 11 notas existem para todo elegível.
- Nenhum título, justificativa, fonte textual, e-mail ou credencial aparece nos
  dados reduzidos.

## 6. Privacidade e limites

- Os identificadores são internos do catálogo e não identificam pessoas.
- Os dados reduzidos não permitem reconstruir o texto historiográfico nem os
  pareceres da curadoria.
- A reprodução matemática não valida historicamente os marcos, as datas ou as
  notas.
- `APROVADO` não é homologação; nenhum candidato está homologado.
- Os protocolos de IA são formalizações retrospectivas; a concordância
  IA–autor não pôde ser autenticada.

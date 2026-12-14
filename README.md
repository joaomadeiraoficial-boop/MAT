# MAT — Modelagem da Aceleração Tecnológica

O MAT é um projeto de pesquisa sobre a história da tecnologia e um sistema
aberto para tornar sua curadoria **reprodutível**. Ele reúne:

- um **catálogo histórico de marcos tecnológicos**;
- um protocolo de curadoria com **11 rubricas** em escala 1–3;
- o **Índice Têmporis**, um índice acumulado ponderado `K(t)`;
- uma **aplicação web em PHP** para consultar, avaliar e auditar os dados;
- dados de reprodução, experimentos e documentação.

> O índice é um **estoque catalogado e ponderado**, não uma medida de toda a
> inovação mundial. Os backtests são retrospectivos e exploratórios. Nota
> proposta por IA, nota provisória e status `APROVADO` não equivalem a
> homologação científica.

## Consultar o catálogo sem credenciais

Use o pacote completo da branch `feature/mat-refinado-0-1`. Com PHP CLI 8.2, na raiz do projeto, execute

```sh
php -S 127.0.0.1:8080 -t MAT_Refinado_0_1
```

Abra [o catálogo público](http://127.0.0.1:8080/index.php?page=catalogo). A página consulta as exportações A e B sem login, MySQL ou IA. O servidor local pode ser encerrado com Ctrl+C. Preserve `reproducao/` ao lado de `MAT_Refinado_0_1/`. A [reprodução dos cálculos](reproducao/INSTRUCOES.md) também dispensa chaves.

O [guia de instalação e IA](MAT_Refinado_0_1/README.md) explica como preparar a curadoria editável e as integrações opcionais. Cada pesquisador usa suas próprias contas, ferramentas e chaves e assume os eventuais custos. Nenhuma credencial do autor é necessária.

## Revisão científica do Índice Têmporis

[Verificação executada](experimentos/revisao_complementar/VERIFICACAO_PUBLICA.md) · [Síntese](experimentos/revisao_complementar/SINTESE_RESULTADOS.md) · [Roteiro](reproducao/ROTEIRO_VERIFICACAO_FINAL.md)

A seleção exploratória de 54 acontecimentos antecedeu o catálogo. A versão A de 07/11/2026 preserva os ensaios iniciais. A versão B de 12/12/2026 amplia o mesmo levantamento e orienta a análise principal. Os 800 registros comuns conservaram as datas, as notas e a elegibilidade. A distribuição temporal das 625 inclusões elegíveis explica a mudança de sinal observada no contraste entre as duas metades do século XX. Esse resultado depende da cobertura e das avaliações disponíveis.

McClellan III e Dorn ofereceram a principal referência historiográfica. O pesquisador definiu as onze rubricas, as três dimensões, a escala e as equações. O [texto de origem](metodologia/ORIGEM_DAS_RUBRICAS.md) descreve essa adaptação. O [manual operacional](metodologia/MANUAL_OPERACIONAL_RUBRICAS.md) propõe limiares para um piloto futuro.

O Gemini auxiliou a extração, a triagem e a preparação para importação. A busca de duplicidades começou para detectar possíveis repetições durante essa extração. A semelhança entre registros exige examinar agente, ato, data e fonte e distinguir invenção, aperfeiçoamento e difusão. A omissão hipotética de 16 registros em B é um ensaio de sensibilidade. Nenhum registro foi excluído em definitivo.

O ChatGPT pesquisou fontes e propôs notas, justificativas e referências em rodadas de dez para facilitar a conferência. O autor revisou as propostas, tomou decisões e registrou pendências. A [rastreabilidade da IA](prompts/RASTREABILIDADE_IA.md) separa o procedimento declarado do [modelo de registro futuro](prompts/modelo_registro_avaliacao.json). Os 2.484 pares de campos com 43 diferenças não identificam avaliadores autenticados. Não se mediu concordância IA–autor nem se demonstrou redução da subjetividade.

O [protocolo de validação](documentacao/validacao/PROTOCOLO.md) e o [formulário em branco](documentacao/validacao/FORMULARIO_AVALIADORES.csv) aguardam anuência do orientador para uso futuro. Consulte as [notas das adições](README_ADICOES_REVISAO.md) e o [manifesto original dos nove itens](MANIFESTO_ADICOES_SHA256.txt).

### Reprodução a partir de um clone

Comece pela [revisão científica](documentacao/REVISAO_CIENTIFICA.md). Use Python 3.12 ou superior, NumPy e PHP CLI 8.2 na raiz do repositório.

```sh
python -m pip install -r experimentos/revisao_complementar/requirements.txt
python experimentos/revisao_complementar/scripts/manifesto.py --publicacao
python experimentos/revisao_complementar/executar.py
python experimentos/revisao_complementar/scripts/conferencia_final.py
```

Os cálculos leem as exportações públicas e escrevem em `reexecucao/`. Não exigem banco, livro, chaves ou chamadas a serviços de IA. Os [dumps sanitizados](MAT_Refinado_0_1/instalacao/banco/LEIA-ME.md) servem à instalação isolada e ao exame do esquema. Os resultados completos estão na [verificação pública](experimentos/revisao_complementar/VERIFICACAO_PUBLICA.md).

## Estrutura do repositório

```text
MAT/
├── MAT_Refinado_0_1/     aplicação PHP + banco + testes (site)
├── prompts/              protocolos de extração (Gemini) e avaliação (ChatGPT)
├── metodologia/          rubricas, equações, critérios e experimentos
├── reproducao/           base_A.json, catálogo ampliado e instruções
├── experimentos/         revisão complementar reproduzível (dados, scripts, resultados)
├── documentacao/         arquitetura, banco e validação futura
├── imagens/              apresentação visual e referência das imagens do site
├── README.md
├── LICENSE               MIT (código) + CC BY-NC-ND (textos e imagens)
├── CITATION.cff
└── requirements.txt
```

## Comece por aqui

| Quero… | Leia |
| --- | --- |
| Conhecer a proposta, os resultados e os limites da pesquisa | [Perguntas frequentes — Índice Têmporis e MAT](documentacao/PERGUNTAS_FREQUENTES.md) |
| Entender o método e as fórmulas | [`metodologia/FORMULAS.md`](metodologia/FORMULAS.md) |
| Ver as 11 rubricas e a escala 1–3 | [`metodologia/RUBRICAS.md`](metodologia/RUBRICAS.md) |
| Conhecer os modelos de previsão | [`metodologia/MODELOS_DE_PREVISAO.md`](metodologia/MODELOS_DE_PREVISAO.md) |
| Ver cobertura, triangulação e verificação | [`documentacao/COBERTURA.md`](documentacao/COBERTURA.md), [`documentacao/TRIANGULACAO.md`](documentacao/TRIANGULACAO.md) e [`documentacao/VERIFICACAO.md`](documentacao/VERIFICACAO.md) |
| Saber quando um marco é aceito | [`metodologia/CRITERIOS_DE_ACEITACAO.md`](metodologia/CRITERIOS_DE_ACEITACAO.md) |
| Reproduzir os números | [`reproducao/INSTRUCOES.md`](reproducao/INSTRUCOES.md) |
| Reexecutar a revisão complementar | [`experimentos/revisao_complementar/README.md`](experimentos/revisao_complementar/README.md) |
| Consultar o esquema dos dados | [`reproducao/ESQUEMA_DADOS.md`](reproducao/ESQUEMA_DADOS.md) |
| Entender a arquitetura e o banco | [`documentacao/ARQUITETURA.md`](documentacao/ARQUITETURA.md) e [`documentacao/BANCO_DE_DADOS.md`](documentacao/BANCO_DE_DADOS.md) |
| Ver o que ainda falta validar | [`documentacao/VALIDACAO_FUTURA.md`](documentacao/VALIDACAO_FUTURA.md) |
| Instalar o site no XAMPP | [`MAT_Refinado_0_1/README.md`](MAT_Refinado_0_1/README.md) |

## O método em uma página

As 11 notas são somadas em três dimensões:

```text
I = 1 + 9 · S_impacto / 12          (4 a 10)
C = S_confiabilidade / 12           (1/3 a 1)
F = 1 + 0,5 · S_fundacional / 9     (7/6 a 1,5)
w_i = (I_i / 10)² · C_i · F_i
K(t) = Σ w_i   para marcos com ano_i ≤ t
```

O índice bruto não depende de ano-base. Normalizações como `1900 = 100` são
apenas formas opcionais de exibição. As projeções usam janelas locais e o erro
é medido por `WAPE` nos cortes elegíveis.

A formulação vigente é a de **12/11/2026** (impacto quadrático). Versões
anteriores permanecem apenas para comparação histórica. Detalhes em
[`metodologia/`](metodologia/).

## Dados

| Conjunto | Conteúdo | Onde |
| --- | --- | --- |
| Base A (07/11/2026) | 800 candidatos, 667 elegíveis, 8.800 critérios | [`reproducao/base_A.json`](reproducao/base_A.json) |
| Catálogo ampliado (12/12/2026) | 1.538 candidatos, 1.292 elegíveis, 1.140 aprovados entre os elegíveis, 556 provisórios, 0 homologados, 16.918 critérios, 2.924 fontes | [`reproducao/catalogo_ampliado.json`](reproducao/catalogo_ampliado.json) |
| Snapshot SQL | Dump comprimido equivalente à Base A | `MAT_Refinado_0_1/instalacao/banco/mat_final_curadoria_snapshot.sql.gz` |

As bases **não são intercambiáveis**. Todo resultado deve citar a base e a
data. Contagens, hashes e comparação entre A e B estão em
[`reproducao/VERSOES_DO_CATALOGO.md`](reproducao/VERSOES_DO_CATALOGO.md) e
[`reproducao/VERSOES.md`](reproducao/VERSOES.md).

> **Indicadores de B.** O JSON carrega os indicadores recuperados por identificador. O PHP os lê diretamente e usa as marcações históricas em arquivos sem esses campos. Não se infere provisoriedade da nota 1. Sem provisórios, A conserva 111 elegíveis e B conserva 736. A [tabela de estados](experimentos/revisao_complementar/TABELA_CRUZADA_CURADORIA.csv) mostra as interseções. O [registro do problema original](experimentos/revisao_complementar/resultados/json_publico.csv) refere-se à exportação anterior.

## Site e curadoria local

Para editar uma cópia própria, consulte o [guia de instalação](MAT_Refinado_0_1/README.md), o [exemplo de configuração](MAT_Refinado_0_1/config.example.php) e o [guia dos bancos](MAT_Refinado_0_1/instalacao/banco/LEIA-ME.md). A consulta pública permanece disponível mesmo com o MySQL desligado.

Páginas principais:

- `index.php?page=observatorio` — acervo e visão geral;
- `index.php?page=temporis` — índice `K(t)` vigente;
- `index.php?page=catalogo` — versões congeladas A e B, notas e K(2026);
- `index.php?page=backtesting` — testes de previsões;
- `index.php?page=metodo` — caderno de fórmulas.

## Testes

```powershell
php MAT_Refinado_0_1\tests\test_core.php
php MAT_Refinado_0_1\tests\test_previsoes_50_anos_snapshot.php
```

As suítes cobrem núcleo, metodologia, integração, previsões e regressões. A
reprodução dos cortes da Base A é verificada por teste automatizado.

## Ciência aberta, com limites explícitos

- O código é aberto (MIT); textos e imagens exigem atribuição e não podem ser
  usados comercialmente nem modificados (CC BY-NC-ND 4.0).
- Mantenha credenciais, dados pessoais e `config.local.php` fora da distribuição. As licenças do projeto não concedem direitos sobre materiais de terceiros.
- Resultados históricos são preservados como registros, não como leituras
  automáticas da curadoria atual.
- O que ainda não foi validado está descrito em
  [`documentacao/VALIDACAO_FUTURA.md`](documentacao/VALIDACAO_FUTURA.md).

## Licença

- **Código:** MIT — consulte [`LICENSE`](LICENSE).
- **Textos, documentos e imagens:** CC BY-NC-ND 4.0.

## Como citar

Consulte [`CITATION.cff`](CITATION.cff) e os [metadados de arquivamento](reproducao/VERSOES.md). Registre o hash completo do commit consultado.

> MADEIRA SOARES FILHO, João Alberto. **MAT — Modelagem da Aceleração
> Tecnológica e Índice Têmporis**. Edição científica TCC-I-2026.12.13. 2026.
> [Repositório MAT](https://github.com/joaomadeiraoficial-boop/MAT/tree/feature/mat-refinado-0-1).

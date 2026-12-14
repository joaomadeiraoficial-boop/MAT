# Arquitetura e funcionamento do MAT

**MAT — Modelagem da Aceleração Tecnológica** | Documentação funcional v1.0, 12/12/2026.

O MAT integra persistência relacional, assistência por inteligência artificial, curadoria humana e cálculo determinístico do Índice Têmporis. A interface web é implementada em PHP com banco relacional MySQL/MariaDB. A descrição abaixo baseia-se no artigo, nas telas apresentadas pelo autor à banca e nos módulos do pacote público de reprodução. Não constitui inventário exaustivo da versão local mais recente.

```mermaid
flowchart TD
    A[Obra historiográfica e fontes complementares] --> B[Gemini: extração por capítulo]
    B --> C[MAT: registro de candidatos e metadados]
    C <--> D[(Banco relacional)]
    C --> E[Rodadas de dez marcos]
    E --> F[ChatGPT: pesquisa e propostas de notas]
    F --> G[Pesquisador: curadoria e revisão]
    G --> D
    D --> H[Seleção computacional de elegíveis]
    H --> I[Pesos e acumulado Têmporis]
    I --> J[Comparações e previsões retrospectivas]
    D --> K[Atlas das Eras]
```

O diagrama representa o procedimento lógico, não uma afirmação de que o ChatGPT foi chamado automaticamente por API pelo MAT. A integração de extração pelo Gemini está documentada no código; a etapa de propostas do ChatGPT foi descrita separadamente no procedimento do autor. Os protocolos formalizados posteriormente estão em `prompts/`.

## Componentes identificados

| Módulo do pacote público | Responsabilidade |
|---|---|
| `app/GeminiMAT.php` | Cliente de solicitações JSON ao Gemini por API. A configuração observada usa temperatura 0 e tipo de resposta JSON. Não comprova a configuração de cada chamada histórica. |
| `app/PontuadorGemini.php` | Rotinas de proposta e verificação de avaliações via Gemini disponíveis no código; sua presença não demonstra que geraram as notas usadas nos experimentos. |
| `app/CuradoriaRodadas.php` | Identificação de candidatos e onze critérios, consultas e organização da curadoria. |
| `app/CuradoriaDatacao.php` | Tratamento de ano validado, intervalos e ano extraído; seleção do ano calculável. |
| `app/TemporisFinal.php` | Filtros, coortes, pesos, série acumulada, transformações de visualização e onze modelos retrospectivos. |
| `app/AtlasReais.php` | Organização e apresentação dos acontecimentos por eras. |

## Persistência e rastreabilidade

As tabelas identificadas no material de reprodução são `cur_candidatos`, `cur_criterios`, `cur_fontes`, `cur_rodadas` e `cur_log`. O campo `id_extracao` liga a ficha aos critérios e às fontes. Os critérios possuem códigos próprios, nota, situação e justificativa; as fontes têm identificação e localizadores; os estados de curadoria registram etapas distintas. Não se deve pressupor que o histórico preserva pares completos de notas de IA e de revisão humana.

## Interfaces e resultados

- Observatório: entrada para os módulos de exploração e pesquisa.
- Atlas das Eras: consulta da distribuição temporal do catálogo, incluindo candidatos datados que podem não ser elegíveis ao cálculo.
- Curadoria e rodadas: acompanhamento do progresso, dossiês, fontes e revisão.
- Têmporis: peso acumulado bruto e opções de visualização.
- Laboratório: ponderações alternativas, previsões e erros retrospectivos.

A interface exibida na defesa é uma versão do sistema em desenvolvimento. A instalação piloto testada na revisão não deve ser confundida com essa interface. Capturas demonstram funcionalidades visíveis, mas não provam uma chamada histórica de IA, autenticação ou validação independente.

## Isolamento da reprodução

O pacote de reprodução usa três classes PHP da aplicação. Os scripts leem as exportações públicas e os dados numéricos reduzidos em JSON, além de tabelas de apoio em CSV. Os CSVs de resultados servem de referência para conferir a reexecução. Não precisa de MySQL, credenciais, servidor web, serviço de IA ou livro. Não executa alterações no banco original. O pacote de experimentos não é uma instalação completa do MAT. As instruções de instalação da aplicação devem permanecer no README existente do projeto; não se presume que a versão atual possua a mesma configuração local do pacote de reprodução.

## Mapa do repositório local

O repositório combina a aplicação web com a documentação de pesquisa:

```text
MAT/
├── MAT_Refinado_0_1/     aplicação PHP, banco, testes e assets
├── prompts/              protocolos de extração (Gemini) e avaliação (ChatGPT)
├── metodologia/          rubricas, fórmulas, modelos, critérios e experimentos
├── reproducao/           base_A.json, catálogo ampliado e versões
├── experimentos/         revisão complementar, scripts, dados JSON e tabelas CSV
├── documentacao/         arquitetura, banco, cobertura e validação
└── imagens/              referência das imagens do site
```

Dentro de `MAT_Refinado_0_1/`:

| Caminho | Papel |
| --- | --- |
| `index.php` | Front controller; valida `?page=` e escolhe a view |
| `app/` | Núcleo: bootstrap, banco, dados, metodologia e curadoria |
| `views/` | Templates PHP das páginas |
| `assets/` | CSS, JS e imagens WebP |
| `actions.php` | Ações de escrita do site |
| `api/` | Endpoints internos |
| `cli/` | Utilitários de linha de comando |
| `database/` | Esquemas, migrações e verificações |
| `tests/` | Suítes PHP de regressão e integração |

Fluxo de uma requisição:

```text
index.php?page=...
  └─ app/bootstrap.php
       ├─ whitelist de páginas
       ├─ views/header.php
       ├─ views/<pagina>.php
       └─ views/footer.php
```

A aplicação usa três bancos: `mat_observatorio` (acervo),
`mat_temporis_curadoria` (curadoria de trabalho) e `mat_final_curadoria`
(base histórica isolada). Tabelas, gate e arquivos de importação estão em
[`BANCO_DE_DADOS.md`](BANCO_DE_DADOS.md). Os protocolos de IA estão em
[`../prompts/LEIA-ME.md`](../prompts/LEIA-ME.md).

# Estado atual — MAT Observatório v6.2

> **Organização do repositório (12/12/2026):** o site continua tendo os mesmos
> endereços (`index.php`, `actions.php`, `export.php`, `api/`). Arquivos
> operacionais foram reunidos em [`../ops/`](../ops/LEIA-ME.md) (SQL de
> diagnóstico e PowerShell de instalação). O snapshot do MAT Final passou a ser
> distribuído comprimido em `instalacao/banco/mat_final_curadoria_snapshot.sql.gz`.
> As 25 imagens de eras e as 9 de pontos de inflexão foram convertidas de PNG
> para WebP (qualidade 82), sem mudança de código: `AtlasReais` e
> `PontosInflexao` já aceitam `.webp`. O histórico do Git foi limpo dos PNGs e
> do `.sql` antigos, reduzindo o repositório de ~100 MB para ~16 MB. A cópia
> integral anterior à limpeza (com PNGs e o `.sql` original) está no bundle
> `MAT_backup_completo_20261212.bundle`; a tag `pre-otimizacao-20261212` marca
> o estado do código antes da reorganização.
>
> **Estrutura de pesquisa (12/12/2026):** a raiz do repositório passou a reunir
> `prompts/`, `metodologia/`, `reproducao/`, `documentacao/` e `imagens/`,
> além de `README.md`, `LICENSE`, `CITATION.cff` e `requirements.txt`. O site
> permanece em `MAT_Refinado_0_1/`, com as mesmas URLs. A triagem assistida foi
> movida para `metodologia/experimentos/`.

**Funcional:** identidade editorial, acervo, dossiês, cronologia, atlas, exportações, autenticação básica, importação CSV em staging, Têmporis experimental, classificação de escopo (sugestão e parecer), sugestão de rubricas, catálogo e vínculos de fontes, detecção de possíveis duplicatas, trilha de revisão.

**Testado aqui:** sintaxe PHP, cálculos de núcleo, classificação, duplicatas por siglas e pré-codificação. Também foram verificadas respostas HTTP das páginas em modo demonstração.

**Não verificado aqui:** execução de consultas e gravações em MariaDB/MySQL reais (ambiente sem `pdo_mysql`); qualidade histórica de marcos; equivalência científica das escalas; migração dos dados pessoais em execução; importações ao vivo de serviços externos; publicação GitHub.

**Próximas prioridades:** validar instalador e migração na sua máquina, ampliar catálogo bibliográfico, revisar decisões e critérios da Têmporis, implementar experimentos históricos e modelagem comparativa. A estética do Observatório fica estável para os próximos commits.

## Atualização corretiva — 0.1.1 (28/10/2026)

- `temporis_series` agora ordena registros internamente, evita que eventos posteriores
  contaminem `K_base` e ignora datas ausentes/inválidas, sem convertê-las em ano zero.
- `Methodology::normalizeCriterion` passa a rejeitar notas fracionárias e entradas
  não numéricas, impedindo truncamento silencioso; campos vazios continuam pendentes.
- Nova suíte `tests/test_regressoes_0_1_1.php` verifica cronologia, dados ausentes,
  datas a.C., invariância de ordenação, rubrica e preservação das equações.
- **Não alterados:** método A, método B, α=0,65, β=2 base, fontes e banco de dados.
- **Ainda pendentes:** paridade total do Lab, testes MySQL no XAMPP, calibração de
  escalas/ano-base, sete evidências de suporte e validação científica da Têmporis.

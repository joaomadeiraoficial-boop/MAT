# Versões — MAT

Registro das versões de software, da metodologia e das bases de dados. Datas no
formato AAAA-MM-DD.

## 1. Software e organização

| Versão | Data | Marco |
| --- | --- | --- |
| Observatório v6.2 / v6.2.1 | 2026 | Base de aplicação herdada (PHP + MySQL), com 17 marcos piloto e schema `mat_observatorio` |
| MAT Refinado 0.1.0 | 2026 | Novo ciclo de organização; **não** reinicia a tecnologia v6.2.1 |
| 0.1.1 | 2026-10-28 | Correções de ordenação da série, rejeição de notas fracionárias e suíte de regressões |
| 0.1.2 | 2026 | Reforço de curadoria, testes e limitações documentadas |
| 0.1.3 | 2026 | Triagem assistida de 750 candidatos (tabelas auxiliares, sem alterar a curadoria) |
| Reorganização do repositório | 2026-12-12 | Estrutura de pesquisa na raiz, site preservado em `MAT_Refinado_0_1/`, imagens em WebP e reorganização das pastas de pesquisa |

> As versões 0.1.x são versões de **organização e curadoria**, não de
> reescrita do método. As equações vigentes estão em
> [`../metodologia/FORMULAS.md`](../metodologia/FORMULAS.md).

## 2. Metodologia

| Formulação | Situação | Observação |
| --- | --- | --- |
| Escala legada 1–5 (`impacto`, `confiabilidade`) | Histórica | Compatibilidade conceitual com a v5.1; conversão provisória em `app/temporis.php` |
| Formulações Legada e Reformulada | Históricas | Mantidas para comparação em `index.php?page=metodo` |
| **Fórmula Final (impacto quadrático)** | **Vigente** | `w = (I/10)² · C · F`, `K(t) = Σ w`, sem ano-base obrigatório |
| Impacto linear | Sensibilidade | Variante de comparação, não padrão |
| Modelos logístico, Gompertz, ímpeto, aceleração etc. | Experimentais | Rotulados como cenários; não substituem o índice bruto |

A documentação vigente da metodologia é datada de **2026-11-12**.

## 3. Bases de dados

| Base | Data | Conteúdo | Situação |
| --- | --- | --- | --- |
| Base A / snapshot | 2026-11-07 | 800 candidatos, 667 elegíveis, 8.800 critérios | Reproduzida por teste; arquivo `reproducao/base_A.json` |
| Ensaio da Fórmula Final | 2026-11-12 | 1.257 elegíveis informados | Registro preservado; não reexecutado neste ambiente |
| Curadoria viva | 2026-11-16 | 1.538 candidatos, 1.292 elegíveis, 16.918 critérios | Reproduzida ao vivo e validada por ferramenta externa |
| Catálogo ampliado | 2026-12-12 | 1.538 candidatos, 1.140 aprovados, 0 homologados, 16.918 critérios, 2.924 fontes | Exportação de `mat_temporis_curadoria` em `reproducao/catalogo_ampliado.json` |

A e B são etapas do mesmo catálogo. Os 800 identificadores comuns preservaram datas, notas, pesos e elegibilidade. Para evitar misturar as populações, identificar a versão e a data em cada resultado.

## 4. Resultados registrados

| Base | Cortes | WAPE |
| --- | --- | --- |
| 2026-11-07 | 5,92% · 6,08% · 0,19% | 31,13% |
| 2026-11-12 | registro preservado | 29,20% |
| 2026-11-16 | 1,94% · 1,28% · 16,65% | 29,16% |

O WAPE é erro agregado retrospectivo, não intervalo de confiança. Detalhes em
[`../metodologia/experimentos/resultados/README.md`](../metodologia/experimentos/resultados/README.md).
A comparação detalhada entre a Base A e o catálogo ampliado (B) está em
[`VERSOES_DO_CATALOGO.md`](VERSOES_DO_CATALOGO.md).

## 5. Convenções de versionamento

- **Software:** `MAJOR.MINOR.PATCH` (semver) para a aplicação em
  `MAT_Refinado_0_1/`.
- **Metodologia:** data da formulação + nome (`Fórmula Final`), pois mudanças
  de equação não são compatíveis entre si.
- **Dados:** data da exportação + SHA-256 do arquivo.
- **Commits:** mensagens em português, com prefixo `feat`, `fix`, `docs` ou
  `chore`.

## 6. Edição científica TCC-I-2026.12.13

A edição de arquivamento identifica o pacote de pesquisa. A aplicação permanece na versão de curadoria 0.1.3. A [execução de referência](../experimentos/revisao_complementar/VERIFICACAO_PUBLICA.md) precedeu a consolidação documental e a publicação do histórico limpo. O comentário do ZIP original identifica a revisão que forneceu os arquivos daquela edição.

Para reproduzir a distribuição científica sanitizada citada no artigo, selecione o commit [`8b46427ec2484c1e7e93169f08e1b82bce9268fe`](https://github.com/joaomadeiraoficial-boop/MAT/tree/8b46427ec2484c1e7e93169f08e1b82bce9268fe) e siga as [instruções](INSTRUCOES.md) na raiz. Registre `git rev-parse HEAD` e confira os manifestos da versão escolhida. A conferência dessa distribuição abrangeu os arquivos e suas somas de integridade, sem nova execução dos ensaios históricos.

**Conteúdo.** O pacote reúne os arquivos públicos da revisão documental, exceto o artigo em revisão. Inclui código, metodologia, protocolos, formulários vazios, as exportações de A e B, quatro bancos sanitizados, resultados, instruções e manifestos. Ficam fora os objetos e o histórico do Git, versões antigas dos bancos, configurações locais, dados privados, a obra de referência e as saídas temporárias. Não usar um clone completo ou o estado da branch principal como pacote de depósito.

**Integridade.** Conferir primeiro o SHA-256 externo do ZIP e depois os arquivos descompactados. Em PowerShell, usar `Get-FileHash -Algorithm SHA256 -LiteralPath "nome-do-arquivo.zip"` e comparar com o arquivo `.sha256` ao lado. Na raiz extraída, executar o primeiro comando abaixo. Ele confere o [manifesto interno](../experimentos/revisao_complementar/MANIFESTO_SHA256.txt), o [manifesto das adições](../MANIFESTO_ADICOES_SHA256.txt) e o [manifesto da distribuição](../MANIFESTO_PUBLICACAO_SHA256.txt). Cada lista cobre os caminhos que enumera. A soma externa identifica o pacote completo.

```sh
python experimentos/revisao_complementar/scripts/manifesto.py --publicacao
python -m pip install -r experimentos/revisao_complementar/requirements.txt
python experimentos/revisao_complementar/executar.py
python experimentos/revisao_complementar/scripts/conferencia_final.py
```

**Dependências.** A [execução documentada](../experimentos/revisao_complementar/VERIFICACAO_PUBLICA.md) utilizou Windows 11, Python 3.12.16, NumPy 2.3.5 e PHP CLI 8.2.12. Para repetir esse ambiente, fixar a versão indicada de NumPy. O [arquivo de dependências](../experimentos/revisao_complementar/requirements.txt) aceita versões de NumPy de 1.26 até antes de 3. O PHP precisa estar no PATH ou na variável `PHP`. MariaDB 10.4.32 foi usado para conferir as [cópias SQL](../MAT_Refinado_0_1/instalacao/banco/LEIA-ME.md), opção separada da análise por JSON. Consulte as [instruções](INSTRUCOES.md).

**Limites.** Os 178 controles aprovados pertencem à execução de referência. A conferência de integridade desta edição é documental. Os 34 casos unitários públicos constituem a parte disponível das 69 verificações históricas. O cenário de 16 omissões está agregado. Os julgamentos de fontes, as interações originais de IA, as perturbações e reamostragens individuais arquivadas não são refeitos integralmente. A avaliação independente permanece proposta.

### Metadados para um depósito futuro

| Campo | Preenchimento previsto |
|---|---|
| Título | MAT — Modelagem da Aceleração Tecnológica e Índice Têmporis |
| Criador | Madeira Soares Filho, João Alberto |
| Tipo, versão e idioma | Software de pesquisa com dados e documentação complementar · TCC-I-2026.12.13 · português |
| Descrição | Implementação do Índice Têmporis e materiais para reproduzir a comparação de duas etapas do mesmo catálogo histórico. Inclui critérios de curadoria, análises de sensibilidade, previsões retrospectivas, limites de reprodução e proposta de validação independente. |
| Palavras-chave | história da tecnologia, Índice Têmporis, curadoria de dados, reprodutibilidade, humanidades digitais |
| Identificadores relacionados | [Repositório](https://github.com/joaomadeiraoficial-boop/MAT), URL permanente da distribuição sanitizada e identificador da revisão que forneceu o ZIP a depositar. Usar a data efetiva de publicação no depósito. |
| Licenças | MIT para o código, incluindo scripts e SQL. CC BY-NC-ND 4.0 para textos, documentação e imagens. Manter os avisos de [LICENSE](../LICENSE) e a atribuição de terceiros. Não conceder direitos adicionais sobre as fontes citadas. |
| Citação | [CITATION.cff](../CITATION.cff) fornece autoria, versão e descrição. Não presumir ORCID, afiliação, financiamento ou DOI. |

**Estado do depósito.** Preparação local, sem envio, reserva de DOI ou publicação no Zenodo. Após autorização, usar o [depósito manual](https://help.zenodo.org/docs/deposit/create-new-upload/) do ZIP conferido e da soma externa. Declarar as [licenças por componente](https://help.zenodo.org/docs/deposit/describe-records/licenses/), revisar a visibilidade e informar a versão. O Zenodo permite [reservar o DOI](https://help.zenodo.org/docs/deposit/describe-records/reserve-doi/) em rascunho ou atribuí-lo na publicação. Citar o DOI da versão apenas depois de publicado. Alterações posteriores dos arquivos devem ser identificadas por [nova versão](https://help.zenodo.org/docs/deposit/manage-versions/).

# Verificação pública — revisão complementar

> Registro histórico preservado. Os hashes, comandos e contagens a seguir descrevem a etapa anterior. Use a [verificação vigente](VERIFICACAO_PUBLICA.md) para executar esta versão. A tabela cruzada contém 32 combinações por versão, 64 no total.

**Data da execução:** 13/12/2026.
**Commit de referência anterior a esta publicação:**
`a49e48321cb3eae9feee4cbc3e8b4c5112f9192b`
(`docs: incorpora revisao metodologica e relatorios de validacao`, 12/12/2026).
Nenhum push ou alteração do GitHub remoto foi feito nesta revisão.

Este documento descreve a reexecução pública do pacote
[`experimentos/revisao_complementar/`](README.md). Ele registra entradas,
comandos, controles, resultados, divergências e limites. A reprodução é
**matemática**: confere contagens, fórmulas, pesos, acumulados, sensibilidades
e previsões. Não é validação histórica, não homologa notas e não autentica a
concordância entre IA e autor.

## 1. Ambiente

| Componente | Versão | Uso |
| --- | --- | --- |
| Windows 10/11 (x64) | — | sistema da execução de referência |
| Python | 3.15.0 | cálculos, conferências e manifesto |
| NumPy | 2.5.4 (referência); 2.5.5 na execução isolada | pesos, bootstrap e modelos |
| PHP CLI | 8.2.12 | 34 casos sintéticos do motor público |
| MySQL / MariaDB | não usado | nenhuma etapa acessa banco |
| Rede / APIs de IA | não usadas | nenhuma etapa consulta serviços externos |

A instalação isolada e os comandos completos estão em
[`AMBIENTE.md`](AMBIENTE.md). O pacote não depende de `pandas`, `requests` ou
de qualquer cliente de banco.

## 2. Entradas e hashes

Os hashes abaixo são SHA-256 dos arquivos usados como entrada ou produzidos
como saída principal. O manifesto do pacote cobre todos os arquivos, exceto
`reexecucao/` e o próprio manifesto.

| Arquivo | Papel | SHA-256 |
| --- | --- | --- |
| [`../../reproducao/base_A.json`](../../reproducao/base_A.json) | snapshot público de A (07/11/2026) | `47fa301738ae5d43569286e6da7af7eaee1bbe34f8c22144dcffb8d87690843b` |
| [`../../reproducao/catalogo_ampliado.json`](../../reproducao/catalogo_ampliado.json) | catálogo público de B, com os booleanos corrigidos | `21e0b99a284dc9f23f03cbb5ddedd9ad757a9a765031423606dd64c14921b3b4` |
| [`dados/base_a.json`](dados/base_a.json) | dados reduzidos de A | `ca4778b23041160c01bc1e71b203ac1f4c6615f64f58961eb51cb8cb770735bc` |
| [`dados/base_b.json`](dados/base_b.json) | dados reduzidos de B | `dba70d7e4039ecb9958efaf58147707c88f7f2d7e7ca7fa474a494b50cedd3a1` |
| [`dados/PROVENIENCIA.json`](dados/PROVENIENCIA.json) | origem, regras e contagens | `f976449a83f182bb544c2a914ee789269af8233c8af448396aa436f11afebfbc` |
| [`resultados/validacao_exportacao.csv`](resultados/validacao_exportacao.csv) | 41 verificações da exportação | `66d8c995ec76355147f137c87a4e62ad92f25faa5d40eaceeeae182b34991e04` |
| `MAT_Refinado_0_1/app/TemporisFinal.php` | motor público usado nos testes | `7f763b12cf851897b130a40e2c034154f0c12d41799e4af2925422ad80b6afb5` |

O arquivo `resultados/json_publico.csv` registra o estado anterior à correção
de B: `notas_provisorias = 0`, `mudancas_provisorio = 556`. Ele é preservado
como evidência da divergência, não como resultado atual.

## 3. Comandos

A partir da raiz do repositório, em ambiente isolado:

```powershell
python -m venv .venv-revisao
.\.venv-revisao\Scripts\Activate.ps1
python -m pip install -r experimentos\revisao_complementar\requirements.txt
python experimentos\revisao_complementar\executar.py
```

Sem PHP, os cálculos centrais continuam:

```powershell
python experimentos\revisao_complementar\executar.py --sem-php
```

Conferência isolada do manifesto e dos links:

```powershell
python experimentos\revisao_complementar\scripts\manifesto.py
```

## 4. Controles executados

A execução completa termina com:

```text
verificação: 156 controles, 0 falhas
Concluído: 156 controles, 0 falhas.
```

Os 156 controles incluem:

- contagens, elegibilidade, pesos e estados de A e B;
- tabela cruzada de 64 combinações por base, com denominadores e percentuais;
- 41 verificações da exportação em `validacao_exportacao.csv`;
- sensibilidade da persistência, confiabilidade por período e bootstrap em
  blocos (30.000 réplicas; 6 intervalos);
- comparação contagem × ponderação em 1.053 cortes e 88 agregados;
- decomposição da ampliação de A para B;
- 176 agregados de modelos, 104 ajustes de saturação, 2.109 previsões válidas
  e 3 casos sem previsão;
- 34 casos públicos do motor PHP, confrontados com os 69 registros unitários
  arquivados (34 por motor);
- coerência dos dados reduzidos, proveniência, links relativos, manifesto
  SHA-256 e ausência de e-mails, senhas, chaves ou credenciais.

As reexecuções são gravadas em `reexecucao/`, artefato local excluído do
manifesto e do ZIP público. As tabelas originais em `resultados/` não são
sobrescritas; apenas `resultados/validacao_exportacao.csv` é regravado como
produto exigido da validação.

## 5. Resultados principais

### 5.1 Contagens

| Base | Candidatos | Elegíveis | Aprovados | Provisórios | Evidência insuficiente | Homologados |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| A | 800 | 667 | 543 | 556 | 265 | 0 |
| B | 1.538 | 1.292 | 1.140 | 556 | 265 | 0 |

O recálculo dos pesos dos 1.959 elegíveis apresentou diferença máxima inferior
a \(10^{-12}\). `APROVADO` é status administrativo; nenhum registro está
homologado.

### 5.2 B sem provisórios

| Indicador | Valor |
| --- | ---: |
| Elegíveis sem provisórios | 736 |
| `K(1900)` | 116,0012818287037 |
| `K(1950)` | 205,27828993055556 |
| `K(2000)` | 374,29669270833335 |
| `K(2026)` | 405,525775462963 |

### 5.3 Ampliação e modelos

- 738 candidatos novos em B; 625 elegíveis.
- Efeito quantidade: `1,8553633262817522`.
- Efeito peso médio: `−0,1503516943373078`.
- WAPE exponencial 50, horizonte 50: **31,127126%** em A e **29,157179%** em B.
- WAPE aceleração local, horizonte 50: **26,024544%** em A.
- Não há superioridade universal demonstrada entre os modelos.

## 6. Divergências

### 6.1 Provisoriedade em B

A exportação pública original de B continha `notas_provisorias = 0`, embora a
base tivesse 556 candidatos provisórios. A revisão recuperou os booleanos
`provisorio` e `evidencia_insuficiente` **por identificador** de uma exportação
histórica privada de 12/12/2026. Eles não foram inferidos das notas nem das
justificativas públicas.

- `provisorio`: `nota_minima_operacional` em `analise_historica_json` **ou**
  critério com `situacao == "PROVISORIA_SEM_EVIDENCIA"`.
- `evidencia_insuficiente`: critério com `situacao == "SEM_EVIDENCIA"` **ou**
  `SEM_EVIDENCIA` na justificativa.

O catálogo público recebeu os booleanos e os metadados da correção sem remover
os campos originais. A divergência afeta os sinalizadores e o subconjunto sem
provisórios; **não altera** `K(t)` calculado com todos os elegíveis, pois o peso
vigente não depende desses booleanos.

### 6.2 Admissibilidade dos motores

O motor público arquivado no repositório
(`MAT_Refinado_0_1/app/TemporisFinal.php`) admite um histórico parcial no caso
sintético e retorna `parcial = 3`. Uma instalação local do MAT fora do
repositório pode conter versão mais restritiva e retornar `parcial = null`.

A diferença é de **admissibilidade**, não de fórmula. Ela não altera os cortes
históricos já avaliados nem os resultados publicados. O pacote usa o motor
público do repositório; os 34 casos públicos são reexecutados e os 34 casos do
motor local permanecem apenas como registro arquivado.

## 7. O que não foi verificado

- A existência, a data e a importância histórica dos marcos.
- Os documentos históricos, as fontes textuais e os pareceres de curadoria.
- As chamadas de IA e a concordância entre IA e autor, que não pôde ser
  autenticada.
- O banco SQL integral e o estado atual da curadoria.
- A lista privada de duplicatas e as exclusões definitivas; os cenários de
  duplicação são hipóteses de sensibilidade.
- A homologação científica, que não existe para nenhum registro.

## 8. Limitações

- A reprodução depende de dados reduzidos. O texto historiográfico não é
  publicado, e a correspondência textual com a obra não é redistribuída.
- Os booleanos corrigidos de B dependem de uma exportação privada. O JSON
  público original, sozinho, não permite recalculá-los.
- O ajuste de Gompertz selecionou a maior assíntota da grade nas 13 origens
  distintas de B, o que limita a interpretação de um teto histórico.
- Os protocolos de IA são formalizações retrospectivas; não são um experimento
  pré-registrado.
- A ausência de homologação é uma limitação, não um resultado neutro.
- A execução em outro sistema pode variar em casas decimais por diferenças de
  biblioteca; as tolerâncias estão declaradas nos scripts.

## 9. Arquivos não publicados

Ficam fora do pacote público, por conterem dados privados ou operacionais:

- `config.local.php` e credenciais;
- pareceres de professores, registros privados e respostas individualizadas de
  IA;
- a lista privada de duplicatas e os relatórios da revisão privada;
- bancos originais e exportações históricas privadas;
- artefatos de `reexecucao/`.

## 10. Reprodução

Para repetir a conferência:

```powershell
python experimentos\revisao_complementar\executar.py
```

O resultado esperado é `156 controles, 0 falhas` e um manifesto SHA-256
atualizado. Qualquer divergência deve ser registrada com a versão do Python,
do NumPy e do PHP, além do hash do arquivo de entrada.

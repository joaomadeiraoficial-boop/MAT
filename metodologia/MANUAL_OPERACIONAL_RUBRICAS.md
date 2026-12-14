# Manual operacional das onze rubricas · proposta para o TCC II

**Versão piloto de 13/12/2026.** Os [descritores históricos](RUBRICAS.md) documentam a escala usada no catálogo. A [origem das rubricas](ORIGEM_DAS_RUBRICAS.md) descreve a adaptação autoral. Os limites abaixo tornam as escolhas observáveis para um futuro [piloto independente](../documentacao/validacao/PROTOCOLO.md). Ainda dependem de calibração e anuência. Nenhum limite foi aplicado às notas históricas ou usado para alterar as [equações](FORMULAS.md).

## Regras comuns

- Delimitar o ato, a tecnologia, a região, o período, o contexto de comparação e a data de corte. Fixar antes da coleta as listas de regiões, grupos, setores e famílias técnicas, as fontes de busca e a duração do acompanhamento. Evitar contar a mesma unidade em sinônimos ou subdivisões sobrepostas.
- Aplicar a categoria mais alta demonstrada dentro do recorte examinado. Para níveis que dependem de uma contagem baixa ou da ausência de sucessores, exigir cobertura suficiente do recorte. Um único relato isolado raramente permite concluir que houve apenas um uso.
- Registrar a afirmação julgada, autoria ou instituição, edição, data, localizador e síntese do conteúdo consultado. Para evidência primária, indicar cota ou identificador, entidade guardiã e trecho ou artefato examinado. Guardar o idioma, a tradução utilizada e as divergências. Conferir as [regras de acesso às fontes](CRITERIOS_DE_ACEITACAO.md).
- Usar 1, 2 ou 3 apenas quando houver fundamento. Se a evidência não distinguir níveis, deixar o campo vazio e registrar a razão no [formulário](../documentacao/validacao/FORMULARIO_AVALIADORES.csv). A prática histórica de registrar alguns mínimos provisórios fica preservada nas exportações. Não imputar 1 por insuficiência no piloto.

Os exemplos são situações didáticas para orientar a leitura das regras. Nenhum representa avaliação coletada ou reclassificação de um marco do MAT.

## Impacto

### 1. Difusão (`impacto_difusao`)

Expansão geográfica do uso efetivo. Serve para separar adoção local de circulação entre regiões.

| Nota | Condição proposta |
|---|---|
| 1 | Uso restrito a uma localidade no recorte coberto. |
| 2 | Duas ou mais localidades de uma só região. |
| 3 | Uso em pelo menos duas regiões predefinidas. |

**Evidência necessária** — Registros de instalação, produção ou utilização com datas e locais identificados.

**Exemplo didático** — Duas oficinas em cidades diferentes da mesma região, em inventário de cobertura suficiente, satisfazem o nível 2.

**Insuficiência documental** — Se só houver anúncio de venda ou o levantamento cobrir uma única oficina sem delimitar a extensão do uso, deixar em branco.

### 2. Magnitude (`impacto_magnitude`)

Mudança de capacidade técnica frente ao processo anterior. Serve para distinguir ganho incremental de mudança funcional.

| Nota | Condição proposta |
|---|---|
| 1 | Melhora o desempenho de uma operação sem substituir etapas. |
| 2 | Substitui ou elimina pelo menos uma etapa para produzir a mesma função final. |
| 3 | Viabiliza no contexto definido uma função antes indisponível, demonstrada em operação. |

**Evidência necessária** — Descrição técnica anterior e posterior, com a mesma unidade de comparação e demonstração da função.

**Exemplo didático** — Se uma máquina substitui uma etapa manual e o produto mantém a função, o nível é 2.

**Insuficiência documental** — Sem descrição do processo de referência ou sem comprovação da nova capacidade, deixar em branco.

### 3. Alcance (`impacto_alcance`)

Diversidade dos grupos de usuários efetivamente atingidos. Serve para medir amplitude social ou ocupacional independentemente da geografia.

| Nota | Condição proposta |
|---|---|
| 1 | Um grupo de usuários. |
| 2 | Dois grupos distintos. |
| 3 | Três ou mais grupos distintos. |

**Evidência necessária** — Relatórios de uso, cadastros ou estudos que identifiquem os grupos segundo a classificação fixada.

**Exemplo didático** — Adoção comprovada por profissionais de enfermagem e de engenharia atende ao nível 2 se forem dois grupos do protocolo.

**Insuficiência documental** — Se o registro mencionar apenas “o público” ou não distinguir perfis, deixar em branco.

### 4. Persistência (`impacto_persistencia`)

Duração do uso ou do efeito técnico observado. Serve para distinguir uso passageiro de continuidade demonstrada sem penalizar automaticamente tecnologias recentes.

| Nota | Condição proposta |
|---|---|
| 1 | Uso encerrado, com duração demonstrada inferior a 10 anos. |
| 2 | Uso encerrado, com duração de pelo menos 10 e menos de 50 anos. |
| 3 | Uso documentado durante pelo menos 50 anos, encerrado ou em curso. |

**Evidência necessária** — Cronologia com início documentado, evidências intermediárias de continuidade e data de abandono ou última observação. Fixar o que conta como continuidade antes de examinar os casos.

**Exemplo didático** — Uso contínuo de 1980 a 2000, encerrado em 2000, corresponde ao nível 2. Um uso iniciado em 2018 e ainda observado em 2026 tem pelo menos oito anos e duração final desconhecida.

**Insuficiência documental** — No segundo exemplo, registrar oito anos mínimos e censura à direita, com nota vazia. Em uso por menos de 50 anos, o seguimento incompleto impede distinguir os níveis finais. Uma última menção não prova abandono. Se nem a continuidade estiver demonstrada, registrar lacuna documental.

## Confiabilidade

### 5. Rastreabilidade (`conf_rastreabilidade`)

Possibilidade de outro pesquisador localizar a prova. Serve para avaliar a verificabilidade da afirmação, separada de sua popularidade.

| Nota | Condição proposta |
|---|---|
| 1 | Menção secundária identificada e consultada, sem remissão recuperável à documentação subjacente. |
| 2 | Passagem secundária precisa com remissão recuperável ao documento de origem. |
| 3 | Fonte primária identificada, localizada e examinada no ponto pertinente. |

**Evidência necessária** — Autoria ou entidade, edição, página, identificador ou cota e indicação do que foi efetivamente lido.

**Exemplo didático** — Uma monografia consultada que identifica uma patente recuperável, ainda sem leitura do original, satisfaz o nível 2.

**Insuficiência documental** — Uma URL sugerida sem qualquer leitura não basta para o nível 1. Registrar acesso pendente.

### 6. Independência (`conf_independencia`)

Número e relação das cadeias de evidência do mesmo fato. Serve para distinguir corroboração de repetição editorial.

| Nota | Condição proposta |
|---|---|
| 1 | Uma cadeia identificada, ainda que reproduzida várias vezes. |
| 2 | Duas ou mais derivações com base comum e contribuição documental própria verificável, sem confirmação inteiramente independente. |
| 3 | Pelo menos duas cadeias de origem independente que sustentam a mesma afirmação. |

**Evidência necessária** — Mapa das citações e da proveniência, com autoria e origem do dado em cada cadeia.

**Exemplo didático** — Três matérias que reproduzem o mesmo comunicado sem acrescentar prova formam uma cadeia, nível 1.

**Insuficiência documental** — Se não for possível rastrear a origem ou detectar dependência entre relatos, registrar incerteza e deixar em branco.

### 7. Datação (`conf_datacao`)

Precisão do intervalo cronológico sustentado para o ato. Serve para explicitar a incerteza de localização no tempo.

| Nota | Condição proposta |
|---|---|
| 1 | Faixa sustentada com mais de 50 anos possíveis. |
| 2 | Faixa sustentada com 2 a 50 anos possíveis, inclusive. |
| 3 | Um único ano ou data mais precisa explicitamente sustentada. |

**Evidência necessária** — Passagem datada ou estimativa com limites, identificando se se trata de descoberta, publicação, fabricação ou adoção. Contar anos possíveis incluindo as extremidades e respeitar a ausência de ano zero na cronologia histórica.

**Exemplo didático** — Um ato localizado entre 1900 e 1904 admite cinco anos possíveis e satisfaz o nível 2.

**Insuficiência documental** — Sem limites defensáveis, ou se a única data disponível for de outro ato, deixar em branco. Anotar aproximações e evitar criar uma precisão artificial.

### 8. Consistência (`conf_consistencia`)

Compatibilidade entre descrições comparáveis do mesmo episódio. Serve para localizar divergências substantivas mesmo quando as fontes são recuperáveis.

| Nota | Condição proposta |
|---|---|
| 1 | Contradição material não resolvida sobre ato, autoria, lugar ou cronologia. |
| 2 | Concordância no ato com ressalva delimitada que não altera sua identidade. |
| 3 | Concordância sobre ato, agente quando identificável, lugar e cronologia na precisão declarada. |

**Evidência necessária** — Cotejo de ao menos dois relatos informativos, com diferenças descritas e dependência examinada em rubrica própria.

**Exemplo didático** — Dois relatos identificam o mesmo lançamento e o mesmo ano, mas divergem sobre o dia sem alterar o episódio. Se o recorte é anual, cabe o nível 2.

**Insuficiência documental** — Um só relato ou cópias sem conteúdo adicional não permitem cotejo. Registrar ausência.

## Fator fundacional

### 9. Aplicabilidade (`fund_pervasividade`)

Diversidade de setores com uso demonstrado. Serve para distinguir versatilidade técnica de simples dispersão geográfica.

| Nota | Condição proposta |
|---|---|
| 1 | Um setor. |
| 2 | Dois setores. |
| 3 | Três ou mais setores. |

**Evidência necessária** — Casos de aplicação classificados por atividade econômica ou técnica segundo lista prévia.

**Exemplo didático** — O uso comprovado em agricultura e transporte corresponde ao nível 2, mesmo numa só região.

**Insuficiência documental** — Se só houver previsão de usos ou não for possível identificar o setor, deixar em branco.

### 10. Aprimoramento (`fund_aprimoramento`)

Gerações de mudanças técnicas rastreáveis que descendem do marco. Serve para avaliar sua contribuição ao desenvolvimento posterior.

| Nota | Condição proposta |
|---|---|
| 1 | Nenhum sucessor encontrado em acompanhamento concluído, com cobertura adequada. |
| 2 | Uma geração documentada de melhoria. |
| 3 | Duas ou mais gerações sucessivas de melhorias demonstradas. |

**Evidência necessária** — Sequência técnica com datas, vínculo entre antecessor e sucessor e descrição das melhorias. Fixar uma janela comparável antes do piloto.

**Exemplo didático** — Duas variantes paralelas derivadas da primeira versão ocupam uma geração. Uma nova melhoria derivada de uma delas demonstra a segunda.

**Insuficiência documental** — Se o acompanhamento for curto demais para distinguir níveis ou se faltar o elo técnico, registrar o motivo da ausência. Não inferir zero sucessores por falta de tempo.

### 11. Complementaridade (`fund_complementaridade`)

Famílias de técnicas que dependem funcionalmente da contribuição. Serve para medir articulação com outras tecnologias, distinguindo-a da mera sucessão.

| Nota | Condição proposta |
|---|---|
| 1 | Uso autônomo demonstrado e nenhuma dependência externa identificada no recorte coberto. |
| 2 | Uma família técnica dependente. |
| 3 | Duas ou mais famílias distintas dependentes. |

**Evidência necessária** — Manuais, diagramas ou relatos técnicos que identifiquem a função necessária e o sistema dependente.

**Exemplo didático** — Três equipamentos da mesma família que requerem o mesmo componente contam como uma família, nível 2.

**Insuficiência documental** — Se as tecnologias apenas coexistirem na mesma época ou a dependência não puder ser verificada, deixar em branco.

## Comparabilidade temporal

Para persistência, relatar por época os casos encerrados, os ainda observados e os de duração desconhecida. Comparar também coortes com tempo potencial de observação equivalente, se o tamanho do painel permitir. Se as datas forem intervalos, só atribuir nota quando todos os valores plausíveis sustentarem a mesma classe. Registrar separadamente os casos em que a proximidade da data de corte impede a classificação. Rever o efeito das faixas sobre fontes antigas e modernas antes de fixar o protocolo. Qualquer sensibilidade a novos limites deve ser definida antes da análise e identificada como tal.

# Experimentos — visão geral

Esta pasta preserva a triagem histórica. As análises das duas versões do catálogo estão na [revisão complementar](../../experimentos/revisao_complementar/README.md).

## Conteúdo versionado

```text
experimentos/
├── scripts/                  scripts da triagem assistida (Python, stdlib)
└── resultados/
    └── triagem_750/          CSVs, planilha, métricas e relatório da triagem
```

- [`scripts/auditar_dump.py`](scripts/auditar_dump.py) — auditoria somente leitura de um dump SQL.
- [`scripts/gerar_sql_triagem.py`](scripts/gerar_sql_triagem.py) — gera o SQL das tabelas auxiliares de triagem.
- [`scripts/INSTALAR_TRIAGEM_ASSISTIDA.sql`](scripts/INSTALAR_TRIAGEM_ASSISTIDA.sql) — instalação das tabelas auxiliares.
- [`resultados/triagem_750/`](resultados/triagem_750/) — resultados da triagem de 750 candidatos.

Detalhes: [`scripts/README.md`](scripts/README.md) e
[`resultados/README.md`](resultados/README.md).

## Reprodução científica

As [instruções](../../reproducao/INSTRUCOES.md) cobrem a versão inicial e o catálogo ampliado. O [código](../../experimentos/revisao_complementar/scripts/) e os [resultados](../../experimentos/revisao_complementar/resultados/) distinguem os cálculos reexecutáveis da avaliação documental. Consulte [cobertura](../../documentacao/COBERTURA.md) e [triangulação](../../documentacao/TRIANGULACAO.md) para os contrastes externos.

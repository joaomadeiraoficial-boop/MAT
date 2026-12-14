# Triagem assistida

Os dois utilitários usam Python 3.12 e a biblioteca padrão. Não se conectam ao banco. Execute na raiz do repositório.

```sh
python -B metodologia/experimentos/scripts/auditar_dump.py
python -B metodologia/experimentos/scripts/gerar_sql_triagem.py
```

Por padrão ambos leem [o dump público de B](../../../MAT_Refinado_0_1/instalacao/banco/mat_temporis_curadoria.sql.gz). Para uma exportação compatível do MariaDB ou phpMyAdmin, informe como primeiro argumento o caminho do arquivo `.sql` ou `.sql.gz`. O SHA-256 nas saídas identifica os bytes da entrada fornecida, inclusive a compressão, quando houver.

O primeiro comando grava a fila completa, a triagem de escopo, os problemas de integridade, a auditoria prioritária e os resumos JSON em `metodologia/experimentos/reexecucao/`. O segundo repete a leitura e grava ali também `INSTALAR_TRIAGEM_ASSISTIDA.sql`. A saída para B tem 1.538 candidatos e 16.918 critérios. Não confunda os indicadores auxiliares da fila com a elegibilidade científica, calculada pelos [scripts da revisão](../../../experimentos/revisao_complementar/README.md).

A [triagem histórica de 750 candidatos](../resultados/triagem_750/) e o [SQL histórico](INSTALAR_TRIAGEM_ASSISTIDA.sql) continuam preservados. A entrada que os originou tem outro hash. Os comandos acima usam o catálogo ampliado e não reconstituem aquele recorte.

O SQL gerado usa `CREATE TABLE IF NOT EXISTS` e `INSERT IGNORE` nas tabelas auxiliares. A cópia pública de B já pode ter entradas de triagens anteriores. O comando preserva as chaves existentes. Se for necessário examinar a carga, use uma instância descartável. Não execute o arquivo sobre o banco de trabalho. A triagem não aprova candidatos nem homologa notas.

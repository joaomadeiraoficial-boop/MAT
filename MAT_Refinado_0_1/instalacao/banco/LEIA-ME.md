# Bancos públicos do MAT

A [reprodução por JSON](../../../reproducao/INSTRUCOES.md) dispensa a instalação de banco. Para examinar o esquema e a curadoria, importe somente as cópias sanitizadas em ambiente descartável.

| Dump | Conteúdo | SHA-256 |
|---|---|---|
| [mat_final_curadoria.sql.gz](mat_final_curadoria.sql.gz) | A · 800 candidatos e 8.800 critérios | `aa02ffdd5fa2d08e1667374514833b10f7e5c7ff59a77d4b4370d0867a8ac3a9` |
| [mat_final_curadoria_snapshot.sql.gz](mat_final_curadoria_snapshot.sql.gz) | A · recorte de 07/11, 800 candidatos e 8.800 critérios | `cd4a0c90bfd0dd998fd8527f364839fab0be22b66446ce97856514ceac8c8822` |
| [mat_observatorio.sql.gz](mat_observatorio.sql.gz) | Acervo de 54 marcos, sem contas | `737cb8dd26cccf671e6030e2f76f60f666ec7129c74a4cae84c548810042314a` |
| [mat_temporis_curadoria.sql.gz](mat_temporis_curadoria.sql.gz) | B · 1.538 candidatos e 16.918 critérios | `219b369b2b33801054c9507b8405c366ef889085831eefac0e3ff3d8e15f0b96` |

## Instalação isolada

1. Use MariaDB com suporte a `utf8mb4`. Verifique os hashes a partir da raiz com `python experimentos/revisao_complementar/scripts/manifesto.py --publicacao`. Extraia o arquivo desejado com uma ferramenta de gzip para obter o `.sql`. O cliente SQL não descompacta o `.gz`.
2. Escolha um banco por vez em uma instância vazia. Os dumps comuns contêm `CREATE DATABASE`, `USE` e substituição de tabelas. Não os execute sobre bases de trabalho. O snapshot não escolhe banco. Use uma base vazia exclusiva para ele. As duas cópias de A têm o mesmo nome de banco por padrão e não devem ser importadas em sequência na mesma base.
3. Em um terminal aberto na pasta com o SQL descompactado, inicie o cliente com `mysql -u SEU_USUARIO -p --default-character-set=utf8mb4`. Use apenas o bloco correspondente no prompt do cliente.

Para B, execute `SOURCE mat_temporis_curadoria.sql;`. Para o Observatório, execute `SOURCE mat_observatorio.sql;`. Para a cópia de A que seleciona o banco automaticamente, use `SOURCE mat_final_curadoria.sql;`. Para o snapshot de A, em outra instância vazia, execute

```sql
CREATE DATABASE mat_final_curadoria CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE mat_final_curadoria;
SOURCE mat_final_curadoria_snapshot.sql;
SELECT COUNT(*) FROM cur_candidatos;
SELECT COUNT(*) FROM cur_criterios;
```

Na aplicação, copie `config.example.php` para `config.local.php` somente no ambiente local. Configure `db_name`, `curadoria_db_name` e `temporis_final_db_name` para os bancos do Observatório, B e A. Não há conta pré-criada. Se precisar editar o acervo local, defina `MAT_EMAIL` e `MAT_SENHA` na sessão, com senha de pelo menos 12 caracteres. Na pasta da aplicação execute `php cli/criar_admin.php "Pesquisador MAT"` e encerre a sessão. O utilitário cria ou atualiza a conta informada.

## Sanitização e conferência

As cópias de distribuição preservam os identificadores científicos, anos, notas, estados e referências. A tabela de usuários está vazia. Foram removidos vínculos pessoais de revisões, nomes operacionais de importação, identificação de revisores e excertos da obra. Campos de texto podem conter marcadores de omissão. Uma citação bibliográfica ou o título da fonte identifica a referência. O livro e as respostas privadas de IA ficam fora da distribuição.

Os quatro dumps foram importados em diretórios de dados independentes com MariaDB 10.4.32, sem rede. No modo de inicialização, os INSERTs foram divididos em lotes menores para respeitar o limite por comando. As 44 tabelas carregaram. As duas visões de B foram consultadas. As exportações de curadoria concordaram com as notas e datas dos JSON reduzidos. Entre elegíveis de A e B há, em cada versão, 556 provisórios e 265 alertas. Os filtros são aplicados somente depois da elegibilidade. Consulte [os resultados](../../../experimentos/revisao_complementar/VERIFICACAO_PUBLICA.md).

# Operações — scripts de instalação e diagnóstico

Esta pasta reúne os arquivos operacionais que antes ficavam soltos na raiz do
projeto. Eles **não são páginas do site**; são executados manualmente no
phpMyAdmin/MySQL, no PowerShell ou lidos como instrução.

## SQL

| Arquivo | Uso |
| --- | --- |
| [`00_CONFERIR_ANTES.sql`](00_CONFERIR_ANTES.sql) | Conferência somente leitura antes de instalar ou migrar. |
| [`MAT_DIAGNOSTICO_POS_INSTALACAO.sql`](MAT_DIAGNOSTICO_POS_INSTALACAO.sql) | Diagnóstico depois de importar um snapshot. |
| [`01_ENRIQUECER_BASE_SEM_APROVAR.sql`](01_ENRIQUECER_BASE_SEM_APROVAR.sql) | Enriquecimento controlado, sem aprovar candidatos. |

Execute sempre **após backup**, escolhendo o banco correto no phpMyAdmin.

## PowerShell

| Arquivo | Uso |
| --- | --- |
| [`INSTALAR_SNAPSHOT_MAT_FINAL.ps1`](INSTALAR_SNAPSHOT_MAT_FINAL.ps1) | Cria e importa o banco isolado `mat_final_curadoria` a partir de `instalacao/banco/mat_final_curadoria.sql.gz`. Recusa a importação se o banco já existir. |
| [`CORRIGIR_APENAS_MENU.ps1`](CORRIGIR_APENAS_MENU.ps1) | Restauração cirúrgica do item de menu legado, com backup automático do `views/header.php`. |

Exemplos (na raiz do projeto):

```powershell
powershell -File .\ops\INSTALAR_SNAPSHOT_MAT_FINAL.ps1
powershell -File .\ops\INSTALAR_SNAPSHOT_MAT_FINAL.ps1 -XamppDir "C:\xampp"
powershell -File .\ops\CORRIGIR_APENAS_MENU.ps1
```

O instalador localiza a raiz do projeto a partir da própria pasta `ops\` e
procura o XAMPP automaticamente; use `-XamppDir` apenas se a detecção falhar.

## Instruções

[`INSTRUCOES_INSTALAR_METODOLOGIA_2026.txt`](INSTRUCOES_INSTALAR_METODOLOGIA_2026.txt)
traz as orientações da metodologia de 2026 para instalação e conferência.

<?php
declare(strict_types=1);
/**
 * Consulta e reprodução sem login, IA ou MySQL: index.php?page=catalogo
 * Banco opcional: use o ambiente do PHP ou copie para config.local.php
 * e preencha apenas a cópia privada. Não publique dados de acesso.
 *
 * IA opcional (instruções em README.md): o CLI lê MAT_GEMINI_API_KEY,
 * MAT_CONFIRMADO_FREE_TIER e MAT_TRIAGEM_PRIVADA no ambiente da sessão.
 * MAT_OLLAMA_MODEL seleciona um modelo do servidor local. A chave da API
 * não deve ir neste arquivo, no HTML, em parâmetros de URL ou no Git.
 * Arquivos .env não são lidos automaticamente.
 */
return [
    'db_host' => getenv('MAT_DB_HOST') ?: '127.0.0.1',
    'db_port' => (int)(getenv('MAT_DB_PORT') ?: 3306),
    'db_name' => getenv('MAT_DB_NAME') ?: 'mat_observatorio',
    'curadoria_db_name' => getenv('MAT_CURADORIA_DB_NAME') ?: 'mat_temporis_curadoria',
    'temporis_final_db_name' => getenv('MAT_FINAL_DB_NAME') ?: 'mat_final_curadoria',
    'db_user' => (string)getenv('MAT_DB_USER'),
    'db_pass' => (string)getenv('MAT_DB_PASS'),
    'reference_year' => 2025,
    'app_name' => 'MAT — Versão Refinada 0.1 | Observatório do Tempo',
];

# MAT · instalação independente

**Cada pesquisador usa contas, ferramentas, modelos e chaves próprios.** Não há conta compartilhada com o autor. O uso de IA é opcional. Assinatura, chamadas de API, processamento, armazenamento e outros custos decorrentes do uso são de responsabilidade de quem os contratar ou executar. Verifique as cotas, a cobrança e as permissões de envio do material antes de usar qualquer serviço.

## 1. Consulta e cálculos sem IA

Obtenha o código da branch `feature/mat-refinado-0-1` em uma pasta nova. Para uma cópia sem o histórico antigo, use o ZIP da branch ou o comando abaixo. O clone de um repositório público dispensa chave de IA.

```sh
git clone --depth 1 --no-tags --single-branch --branch feature/mat-refinado-0-1 https://github.com/joaomadeiraoficial-boop/MAT.git MAT
cd MAT
php -S 127.0.0.1:8080 -t MAT_Refinado_0_1
```

Abra [o catálogo público](http://127.0.0.1:8080/index.php?page=catalogo). Basta PHP CLI 8.2 com JSON e sessões para a consulta local. O servidor atende somente na máquina do pesquisador. Para encerrá-lo, pressione Ctrl+C. Não exponha o servidor de desenvolvimento à internet. Com Apache, aponte a raiz web para `MAT_Refinado_0_1/` e mantenha a pasta irmã `reproducao/` legível pelo PHP. Preserve o restante do projeto fora da raiz web.

- Sem configuração de banco e com o pacote completo, a página inicial abre o catálogo ampliado. Selecione B para a exportação de 12/12/2026 ou A para a de 07/11/2026. Pesquise por ID, título ou ano usado no índice. O filtro de elegibilidade afeta a lista. Os totais e K(2026) sempre descrevem a versão inteira.
- A página usa o [motor vigente](app/TemporisFinal.php) em memória, sem chamada de IA. Não grava notas ou atualiza os JSON. A consulta não exige configurar o modelo, copiar o arquivo de exemplo ou importar SQL.
- As telas de curadoria e o Atlas dependem dos respectivos bancos. `index.php?page=temporis&fonte=snapshot` abre exclusivamente o recorte histórico de A. O ZIP compacto em `instalacao/` também cobre somente A.
- O [roteiro científico](../reproducao/INSTRUCOES.md) descreve a reprodução completa com PHP CLI, Python e NumPy. Depois de instalar as dependências, o cálculo dos resultados publicados independe de conexão a provedores de IA.

Para conferir a instalação na raiz do repositório sem disparar pesquisas ou chamadas de IA, execute

```sh
php MAT_Refinado_0_1/tests/test_instalacao_offline.php
python experimentos/revisao_complementar/scripts/manifesto.py --publicacao
```

O primeiro comando confere as contagens e o índice das duas versões. Se `pdo_sqlite` estiver disponível, testa ainda a separação de lotes em memória. O segundo verifica os hashes dos arquivos da distribuição.

## 2. Banco e conta próprios para edição

1. Em uma instância nova de MariaDB ou MySQL, siga o [guia das cópias sanitizadas](instalacao/banco/LEIA-ME.md). Use `pdo_mysql` no PHP. Não importe os dumps sobre uma base em uso. A conta do banco e a conta administrativa do MAT têm finalidades diferentes.
2. Configure uma conta própria do banco com permissões adequadas à sua instalação. Na pasta da aplicação, copie [config.example.php](config.example.php) para `config.local.php` apenas se ainda não houver uma configuração privada. Altere somente a cópia ou defina no processo do PHP `MAT_DB_USER`, `MAT_DB_PASS` e, se necessário, `MAT_DB_HOST`, `MAT_DB_PORT`, `MAT_DB_NAME`, `MAT_CURADORIA_DB_NAME` e `MAT_FINAL_DB_NAME`. O ambiente do terminal pode diferir do ambiente do Apache. Uma configuração local existente tem precedência.
3. Para criar a sua conta administrativa em um banco local próprio, defina `MAT_EMAIL` e `MAT_SENHA` na sessão do terminal, com senha de pelo menos 12 caracteres. Na pasta `MAT_Refinado_0_1/`, execute `php cli/criar_admin.php "Nome do pesquisador"`. O comando atualiza a conta se o e-mail já existir. Encerre a sessão depois do uso. Não há senha padrão.
4. Mantenha `config.local.php`, segredos e saídas de trabalho fora dos arquivos públicos. Prefira variáveis de ambiente para senhas. O PHP não lê arquivos `.env` automaticamente. O Git ignora a configuração local, variantes de `.env` e cópias de editor. Não force a inclusão com `git add -f`. Para conferir, execute `git check-ignore -v config.local.php .env .env.local .env.production` na pasta da aplicação. O Git não deixa de rastrear automaticamente um arquivo já incluído em outro commit.

## 3. IA opcional

A instalação de consulta e a reprodução não usam estas integrações. Para novos trabalhos, utilize uma instalação privada por pesquisador. Não coloque chaves em URLs, comandos gravados no histórico, CSVs, JavaScript, mensagens ou arquivos versionados. Não envie dados pessoais nem trechos sem autorização. Avaliações sugeridas exigem revisão humana.

### Gemini para propostas de pontuação

O laboratório de linha de comando lê a chave **somente da sessão**. Requer cURL, uma conta e um projeto próprios no [Google AI Studio](https://aistudio.google.com/apikey). Consulte as [instruções de chaves](https://ai.google.dev/gemini-api/docs/api-key) e as [condições de cobrança](https://ai.google.dev/gemini-api/docs/pricing). A configuração não comprova gratuidade.

Na aplicação local, importe um CSV próprio e autorizado em `index.php?page=importar`. Use as colunas `titulo`, `ano`, `fonte`, `trecho_evidencia` e, se aplicáveis, `pagina_livro`, `pagina_pdf` e `id_extracao`. Identifique o número do lote na tela de importação. Em `MAT_Refinado_0_1/`, substitua 12 pelo número local. O diagnóstico lê o lote e grava apenas saídas privadas, sem chamar o Gemini.

```sh
php cli/laboratorio_cientifico.php --modo=diagnostico --lote=12
```

Escolha o modelo disponível em sua própria conta. O modo de pontuação exige confirmação prévia de projeto sem faturamento. Se não puder confirmar essa condição, mantenha o modo desligado. `MAT_CONFIRMADO_FREE_TIER=SIM` é uma declaração do usuário. Não altera o plano nem certifica a ausência de cobrança. O exemplo abaixo envia até uma solicitação real, somente se houver item apto e as condições estiverem satisfeitas. Execute-o apenas quando desejar usar o serviço.

```powershell
$lote = Read-Host "ID do seu lote"
$modelo = Read-Host "Nome do seu modelo Gemini, com prefixo gemini-"
if ((Read-Host "Projeto sem faturamento conferido e envio autorizado? Digite SIM") -eq "SIM") {
    $chave = Read-Host "Sua chave Gemini" -AsSecureString
    try {
        $env:MAT_GEMINI_API_KEY = [System.Net.NetworkCredential]::new("", $chave).Password
        $env:MAT_CONFIRMADO_FREE_TIER = "SIM"
        php cli/laboratorio_cientifico.php --modo=pontuar --lote=$lote --modelo=$modelo --limite=1
    } finally {
        $env:MAT_GEMINI_API_KEY = $null
        $env:MAT_CONFIRMADO_FREE_TIER = $null
        $chave.Dispose()
    }
}
```

A origem é a tabela de importação do pesquisador. A opção `--lote` seleciona somente o lote indicado. Sem a opção, permanece o caminho legado que procura o lote histórico de 300 itens pelo nome, ausente das cópias sanitizadas. As propostas ficam em `importacao-ID/` do diretório privado. Não substituem as exportações oficiais.

### Ollama local

Para usar o assistente de fichas, instale o Ollama e baixe um modelo compatível com respostas JSON estruturadas. Use um modelo local e confira a [configuração do servidor Ollama](https://docs.ollama.com/api/introduction). O MAT envia o pedido por cURL para `http://127.0.0.1:11434/api/chat`. Escolha o modelo com `MAT_OLLAMA_MODEL` no ambiente do processo PHP antes de iniciá-lo. A opção padrão é `qwen3.5:4b`. A geração local com modelo baixado dispensa chave de nuvem. O endereço local, por si só, não garante que um modelo remoto não seja usado pelo servidor.

Após entrar com a própria conta na instalação com banco, abra uma ficha e acione o assistente se desejar. O envio ocorre por ação explícita. Verifique se o modelo e os termos de uso atendem à sua política de dados.

### ChatGPT e ferramentas externas

O uso histórico do ChatGPT foi assistido pelo pesquisador. Quem optar por repetir esse trabalho pode usar os [roteiros publicados](../prompts/LEIA-ME.md) em sua própria ferramenta e conta. O acesso ao site e o cálculo não pedem login de ChatGPT, Codex ou OpenAI. O modo pago de `cli/pipeline_cientifico.php` continua desativado. Não é necessário definir `MAT_OPENAI_API_KEY`. O uso do Codex na revisão não constitui dependência de execução.

### Saídas privadas

O diretório padrão das rotinas de triagem é `.mat/triagem` dentro da pasta pessoal do usuário do PHP. Para escolher outro local, defina `MAT_TRIAGEM_PRIVADA` com um caminho absoluto fora do repositório e da raiz web, de acesso restrito. Use uma pasta diferente por pesquisador e instalação. Se já houver resultados na antiga pasta privada, aponte a variável para ela. Nenhum arquivo é movido automaticamente. Use o mesmo ambiente no terminal e no servidor local quando precisar consultar as mesmas saídas.

## 4. Referências da aplicação

Consulte o [índice da documentação](docs/INDICE.md), a [arquitetura](../documentacao/ARQUITETURA.md) e os [protocolos de IA](../prompts/RASTREABILIDADE_IA.md). Os guias de versões antigas registram o histórico. Para uma instalação nova, use os passos acima. O [licenciamento original](../LICENSE) continua aplicável.

## Nome e regras da fase

A marca `MAT — Observatório do Tempo` continua; **Versão Refinada 0.1** é o rótulo do novo ciclo e aparece nos títulos e no rodapé. Não confunda `0.1.0` (ciclo novo) com as versões internas legadas `6.2/6.8`, nem com validação científica do índice.

O desenvolvimento seguinte começa pela **paridade funcional com o Lab antigo**, e não pelo módulo preditivo. Consulte a tabela LF01–LF25 do caderno técnico.

### Atualização corretiva 0.1.1

A série histórica foi corrigida para ordenar datas internamente e calcular `K_base`
apenas com eventos até o ano-base. Notas fracionárias dos sete critérios agora
são rejeitadas. Detalhes e regressões: [`docs/CORRECOES_0_1_1.md`](docs/CORRECOES_0_1_1.md).

As fórmulas e escalas originais **não foram alteradas**. Não houve migração de
banco nesta revisão. Esta atualização não constitui validação científica.

### Revisão corretiva 0.1.2 (05/11/2026)

Reforço da curadoria humana, integridade de fontes, fila de dossiês incompletos, proteção de aprovação após alteração, datas pré-históricas, verificação de CSV, relatórios, sensibilidade leave-one-out e concordância de avaliadores. **Leia [`docs/notas/MELHORIAS_E_LIMITACOES_0_1_2.md`](docs/notas/MELHORIAS_E_LIMITACOES_0_1_2.md) e [`docs/guias/GUIA_XAMPP_0_1_2.md`](docs/guias/GUIA_XAMPP_0_1_2.md) antes de instalar.** Esta revisão ainda requer teste com o banco científico real e não constitui validação histórica.

# Ambiente de reprodução

Use Python 3.12 ou superior, [NumPy](requirements.txt) e PHP CLI disponível como `php` no PATH. Para usar outro caminho, configure a variável `PHP` com o executável. Remova eventuais substituições de `TEMPORIS_ENGINE` antes dos testes oficiais. A execução de referência utilizou Windows 11, Python 3.12.16, NumPy 2.3.5 e PHP 8.2.12.

A instalação mínima, a partir da raiz, é `python -m pip install -r experimentos/revisao_complementar/requirements.txt`. O [roteiro](../../reproducao/INSTRUCOES.md) mostra a sequência completa. Se a instalação for feita em ambiente virtual, execute os comandos com o Python desse ambiente.

A opção `--sem-php` de `executar.py` executa a parte Python. Nessa modalidade não são conferidos os 34 testes PHP. A conferência independente de ponta a ponta requer o PHP. `--sem-manifesto` omite o controle interno durante o desenvolvimento. `scripts/manifesto.py --gerar` é reservado ao preparo de uma nova distribuição. A verificação normal é somente leitura para os arquivos versionados.

A reprodução numérica dispensa MariaDB e as chaves de IA. A [instalação dos bancos](../../MAT_Refinado_0_1/instalacao/banco/LEIA-ME.md) é opcional. Em um clone completo com os dumps, o total é de 178 controles. A retirada de um dump opcional reduz o número de comparações de proveniência e invalida o manifesto da distribuição completa.

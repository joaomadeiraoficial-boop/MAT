<?php
declare(strict_types=1);
if (PHP_SAPI !== 'cli') { http_response_code(403); exit('Somente CLI'); }
require __DIR__.'/../app/bootstrap.php';
if(!db()){fwrite(STDERR,"Banco indisponivel. Importe database/schema.sql e configure config.local.php.\n");exit(1);}
if ($argc === 2) {
    $name = $argv[1];
    $email = (string)getenv('MAT_EMAIL');
    $password = (string)getenv('MAT_SENHA');
} elseif ($argc === 4) {
    // Compatibilidade com instalações anteriores.
    [, $name, $email, $password] = $argv;
} else {
    fwrite(STDERR, "Defina MAT_EMAIL e MAT_SENHA na sessão e use php cli/criar_admin.php NOME\n");
    exit(1);
}
if(!filter_var($email,FILTER_VALIDATE_EMAIL)||strlen($password)<12){fwrite(STDERR,"Email invalido ou senha com menos de 12 caracteres.\n");exit(1);}
$stmt=db()->prepare('INSERT INTO usuarios(nome,email,senha_hash) VALUES(?,?,?) ON DUPLICATE KEY UPDATE nome=VALUES(nome),senha_hash=VALUES(senha_hash)');
$stmt->execute([$name,$email,password_hash($password,PASSWORD_DEFAULT)]);
echo "Usuário local criado ou atualizado.\n";

<?php
declare(strict_types=1);
if(PHP_SAPI!=='cli'||$argc!==3)exit("Uso: php reproduzir.php DIRETORIO_APP DIRETORIO_JSON\n");
$src=$argv[1];$json=$argv[2];
$arquivos=['CuradoriaRodadas.php'=>'3ceecb11fe5db9ec737cfb10db2f352581efa5acebbb7c80a682fd6cdab0a921','CuradoriaDatacao.php'=>'83547fff873a0167a08053189a779506590bd60178994e9414f05d59c08a289d','TemporisFinal.php'=>'7f763b12cf851897b130a40e2c034154f0c12d41799e4af2925422ad80b6afb5'];
foreach($arquivos as $k=>$h)if(hash_file('sha256',"$src/$k")!==$h)throw new Exception("Motor divergente: ".$k);
require_once "$src/TemporisFinal.php";
function igual(float $x,float $esperado):void{if(abs($x-$esperado)>1e-8)throw new Exception('Saída não confere');}
$out=[];
foreach(['B'=>['catalogo_ampliado','54dddb2fabcb4db442ec2b60692a0595e6e43747fde193f33164c1e2ac406785',1292,459.46280381944445,29.157179340728188],'A'=>['base_A','47fa301738ae5d43569286e6da7af7eaee1bbe34f8c22144dcffb8d87690843b',667,155.48620659722224,31.127126462777607]] as $b=>[$nome,$hash,$n,$K,$w]){
 $p="$json/$nome.json";
 if(hash_file('sha256',$p)!==$hash)throw new Exception("JSON divergente: ".$nome);
 $x=json_decode(file_get_contents($p),true,512,JSON_THROW_ON_ERROR);
 $c=[];
 foreach($x['criterios'] as $r)$c[$r['id_extracao']][$r['codigo']]=$r;
 $a=TemporisFinal::processar($x['candidatos'],$c,2026);
 $pts=$a['pontos'];igual(count($pts),$n);
 $out[$b]['elegiveis']=count($pts);
 $out[$b]['provisorios_lidos_no_json']=$a['audit']['notas_provisorias'];
 foreach(['quadratica','contagem'] as $serie){
  $tmp=$pts;
  if($serie==='contagem')foreach($tmp as $i=>$v)$tmp[$i]['pesos']['quadratica']=1.;
  $l=TemporisFinal::linha($tmp,'quadratica');
  foreach([1900,1950,2000,2026] as $t)$out[$b][$serie]['niveis'][$t]=TemporisFinal::k($l,$t);
  if($serie==='quadratica')igual(TemporisFinal::k($l,2026),$K);
  foreach(array_keys(TemporisFinal::MODELOS) as $m)foreach([10,25,50,100] as $h){
   $r=TemporisFinal::validar($l,$m,$h);
   if($serie==='quadratica'&&$m==='exponencial50'&&$h===50)igual($r['wape'],$w);
   $out[$b][$serie]['modelos'][$m][$h]=$r;
  }
 }
}
echo json_encode($out,JSON_THROW_ON_ERROR|JSON_UNESCAPED_UNICODE|JSON_PRETTY_PRINT)."\n";


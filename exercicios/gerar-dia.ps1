$hoje = Get-Date
$ano = $hoje.ToString("yyyy")
$mes = $hoje.ToString("MM")
$dia = $hoje.ToString("dd")
$pasta = "exercicios\$ano\$mes\$dia"

if (Test-Path $pasta) {
    Write-Host "Pasta de hoje ja existe: $pasta"
    exit
}

mkdir $pasta -Force | Out-Null

1..10 | ForEach-Object {
    $n = "{0:D2}" -f $_
    "# Exercicio $n`n" | Out-File "$pasta\ex$n.py" -Encoding utf8
}

New-Item "$pasta\test_exercicios.py" -ItemType File | Out-Null
"# Exercicios de $dia/$mes/$ano`n`nTema: `n`n## Commits do dia`n" | Out-File "$pasta\README.md" -Encoding utf8

Write-Host "Criado: $pasta com ex01.py ate ex10.py"
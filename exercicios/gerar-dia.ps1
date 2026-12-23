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
New-Item "$pasta\exercicios.py" -ItemType File | Out-Null
New-Item "$pasta\test_exercicios.py" -ItemType File | Out-Null
"# Exercicios de $dia/$mes/$ano`n`nTema: `n" | Out-File "$pasta\README.md" -Encoding utf8

Write-Host "Criado: $pasta"
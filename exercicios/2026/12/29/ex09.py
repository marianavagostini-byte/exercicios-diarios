# Ex09 - Evidencia em caso de falha (relatorio de falhas)
# Enunciado: implemente salvar_evidencia(page, nome) tirando screenshot em
# evidencias/<nome>.png (criando a pasta se nao existir) e retornando o
# caminho como str. Complete o teste usando tmp_path ou a pasta evidencias
# e validando que o arquivo existe e tem tamanho > 0.
# Entrada: page aberta + "home" -> Saida: "evidencias/home.png" existente.
from pathlib import Path
from playwright.sync_api import Page

def salvar_evidencia(page: Page, nome: str) -> str:
    ...

def test_salvar_evidencia(page: Page) -> None:
    ...

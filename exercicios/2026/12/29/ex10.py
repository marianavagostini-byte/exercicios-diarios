# Ex10 - Pipeline E2E: extrair, validar e salvar JSON
# Enunciado: implemente coletar_livros(page) retornando lista de dicts com
# titulo, preco (float) e disponibilidade dos cards da home. Complete o
# teste: coleta, valida cada livro (titulo nao vazio, preco > 0), salva em
# tmp_path / "livros.json" e relê o arquivo conferindo a quantidade.
# Entrada: fixture page + tmp_path. Saida: JSON com 20 livros validos.
import json
from pathlib import Path
from playwright.sync_api import Page

def coletar_livros(page: Page) -> list[dict]:
    ...

def test_pipeline_coleta_json(page: Page, tmp_path: Path) -> None:
    ...

# Ex05 - Extracao de titulos validada em teste
# Enunciado: implemente extrair_titulos coletando o atributo title de cada
# link dentro de article.product_pod h3 a. Complete o teste: abre a home,
# extrai e valida que ha 20 titulos, nenhum vazio e nenhum duplicado.
# Entrada: fixture page. Saida: list[str] com 20 titulos unicos.
from playwright.sync_api import Page

def extrair_titulos(page: Page) -> list[str]:
    ...

def test_extrair_titulos(page: Page) -> None:
    ...

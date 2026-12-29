# Ex01 - Teste E2E do titulo da home
# Enunciado: escreva um teste pytest que abre https://books.toscrape.com/
# e valida, com expect do Playwright, que o titulo da pagina contem "Books to Scrape".
# Entrada: fixture page (pytest-playwright). Saida: teste passando sem assert manual de titulo.
import re
from playwright.sync_api import Page, expect

def test_home_title(page: Page) -> None:
    ...

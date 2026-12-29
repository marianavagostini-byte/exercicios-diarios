# Ex06 - Teste de formato do preco do primeiro livro
# Enunciado: abra a home, pegue o texto de .price_color do primeiro card e
# valide com regex que segue o padrao libra + numero com 2 casas decimais.
# Entrada: fixture page. Saida: teste passando; falha se o formato mudar.
import re
from playwright.sync_api import Page

def test_first_book_price_format(page: Page) -> None:
    ...

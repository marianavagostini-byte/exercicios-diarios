# Ex03 - Teste de quantidade de livros na pagina
# Enunciado: abra a home e valide que existem exatamente 20 cards de livro
# (article.product_pod) na primeira pagina, usando expect(...).to_have_count(...).
# Entrada: fixture page. Saida: teste passando com a contagem exata.
from playwright.sync_api import Page, expect

def test_book_count_first_page(page: Page) -> None:
    ...

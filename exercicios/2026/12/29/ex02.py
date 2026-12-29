# Ex02 - Teste de clique em categoria
# Enunciado: abra a home, clique no link da categoria "Travel" usando get_by_role
# e valide que o heading principal da pagina de destino e "Travel".
# Entrada: fixture page. Saida: teste passando apos a navegacao.
from playwright.sync_api import Page, expect

def test_category_travel_click(page: Page) -> None:
    ...

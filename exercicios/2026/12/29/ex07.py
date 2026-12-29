# Ex07 - Teste de navegacao para a proxima pagina
# Enunciado: abra a home, clique no link "next" (get_by_role) e valide que
# a URL contem "page-2" e que o primeiro titulo da pagina 2 e diferente
# do primeiro titulo da pagina 1.
# Entrada: fixture page. Saida: teste passando apos a paginacao.
import re
from playwright.sync_api import Page, expect

def test_next_page_navigation(page: Page) -> None:
    ...

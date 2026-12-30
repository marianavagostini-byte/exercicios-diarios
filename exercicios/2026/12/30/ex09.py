# Ex09 - Traduzir Selenium -> Playwright (diferencas principais)
# Selenium:  driver.find_element(By.LINK_TEXT, "Travel").click()
# Playwright: page.get_by_role("link", name="Travel").click()
# Enunciado: implemente equivalente_playwright(acao_selenium) retornando a
# traducao para estes casos exatos, e "sem equivalente direto" nos demais:
#   "driver.get(url)" -> "page.goto(url)"
#   "driver.title" -> "page.title()"
#   "elemento.click()" -> "locator.click()"
#   "campo.send_keys(texto)" -> "locator.fill(texto)"
# Entrada: "driver.get(url)" -> Saida: "page.goto(url)"
def equivalente_playwright(acao_selenium: str) -> str:
    ...

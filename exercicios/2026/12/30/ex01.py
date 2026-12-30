# Ex01 - Reconhecer: webdriver, get e title
# Trecho Selenium para reconhecer:
#   driver = webdriver.Chrome()
#   driver.get("https://books.toscrape.com/")
#   print(driver.title)
# Enunciado: implemente titulo_da_pagina(driver, url) que abre a url com
# driver.get(url) e retorna driver.title sem espacos nas pontas.
# Entrada: driver falso/aberto + url -> Saida: titulo (str)
from typing import Any

def titulo_da_pagina(driver: Any, url: str) -> str:
    ...

# Ex03 - Reconhecer: find_elements (plural) e .text
# Trecho Selenium para reconhecer:
#   cards = driver.find_elements(By.CSS_SELECTOR, "article.product_pod")
#   titulos = [c.text for c in cards]
# Enunciado: implemente textos_dos_elementos(elementos) retornando a lista
# de .text de cada elemento, ignorando textos vazios e removendo espacos
# das pontas, na ordem original.
# Entrada: [el(" Dune "), el(""), el("It")] -> Saida: ["Dune", "It"]
from typing import Any

def textos_dos_elementos(elementos: list[Any]) -> list[str]:
    ...

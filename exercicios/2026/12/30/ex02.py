# Ex02 - Reconhecer: find_element e By
# Trecho Selenium para reconhecer:
#   campo = driver.find_element(By.ID, "search")
#   botao = driver.find_element(By.CSS_SELECTOR, "button.primary")
# Enunciado: implemente localizar(driver, estrategia, valor) retornando
# driver.find_element(estrategia, valor). Levante ValueError se valor
# estiver vazio. A estrategia chega pronta (ex.: By.ID), nao crie aqui.
# Entrada: driver, By.ID, "search" -> Saida: elemento localizado
from typing import Any

def localizar(driver: Any, estrategia: Any, valor: str) -> Any:
    ...

# Ex08 - Reconhecer: screenshot e driver.quit() no finally
# Trecho Selenium para reconhecer:
#   try: driver.save_screenshot("erro.png")
#   finally: driver.quit()
# Enunciado: implemente capturar_e_fechar(driver, caminho) que chama
# driver.save_screenshot(caminho) e garante driver.quit() mesmo se o
# screenshot levantar excecao (a excecao deve continuar subindo).
# Entrada: driver + "erro.png" -> Saida: caminho (str), driver fechado
from typing import Any

def capturar_e_fechar(driver: Any, caminho: str) -> str:
    ...

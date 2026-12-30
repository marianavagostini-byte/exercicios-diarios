# Ex05 - Reconhecer: espera explicita com WebDriverWait e EC
# Trecho Selenium para reconhecer:
#   WebDriverWait(driver, 10).until(
#       EC.presence_of_element_located((By.CSS_SELECTOR, ".resultado")))
# Enunciado: implemente esperar_elemento(wait, condicao) retornando
# wait.until(condicao). Nao use time.sleep: a condicao ja chega pronta.
# Entrada: objeto wait + condicao -> Saida: retorno de wait.until(...)
from typing import Any

def esperar_elemento(wait: Any, condicao: Any) -> Any:
    ...

# Ex06 - Reconhecer o problema: time.sleep fixo e fragil
# Trecho fragil para reconhecer:
#   driver.get(url); time.sleep(5); driver.find_element(By.ID, "ok").click()
# Enunciado: implemente diagnostico_espera(codigo) retornando um dict com
# as chaves "usa_sleep", "usa_wait_explicito" e "fragil" (bool). Fragil =
# usa time.sleep e nao usa WebDriverWait. Procure no texto do codigo.
# Entrada: "time.sleep(5)" -> Saida: {"usa_sleep": True,
#   "usa_wait_explicito": False, "fragil": True}
def diagnostico_espera(codigo: str) -> dict[str, bool]:
    ...

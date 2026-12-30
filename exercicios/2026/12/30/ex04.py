# Ex04 - Reconhecer: send_keys, clear e click em formulario
# Trecho Selenium para reconhecer:
#   campo.clear(); campo.send_keys("python"); botao.click()
# Enunciado: implemente preencher_e_enviar(campo, botao, texto) que, nesta
# ordem: limpa o campo, digita o texto e clica no botao. Se texto estiver
# vazio apos strip, levante ValueError sem tocar nos elementos.
# Entrada: campo, botao, "python" -> Saida: None (acoes executadas)
from typing import Any

def preencher_e_enviar(campo: Any, botao: Any, texto: str) -> None:
    ...

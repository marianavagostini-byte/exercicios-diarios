# Ex07 - Reconhecer: get_attribute e leitura de link
# Trecho Selenium para reconhecer:
#   href = link.get_attribute("href")
#   texto = link.text
# Enunciado: implemente dados_do_link(link) retornando
# {"texto": link.text com strip, "href": link.get_attribute("href") ou ""}.
# Se get_attribute retornar None, use "" no lugar.
# Entrada: link com text " Travel " e href "/travel" ->
# Saida: {"texto": "Travel", "href": "/travel"}
from typing import Any

def dados_do_link(link: Any) -> dict[str, str]:
    ...

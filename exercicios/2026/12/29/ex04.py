# Ex04 - Validacao de extracao: parse de preco
# Enunciado: implemente parse_preco removendo o simbolo da libra e espacos,
# retornando float. Levante ValueError para texto vazio ou sem numero.
# Entrada: "£51.77" -> Saida: 51.77 | Entrada: "" -> ValueError
# Depois complete o teste cobrindo os dois casos.
import pytest

def parse_preco(texto: str) -> float:
    ...

def test_parse_preco() -> None:
    ...

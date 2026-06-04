import os

def entrada_valida(letra: str) -> bool:
    """Verifica se o usuário digitou exatamente uma letra do alfabeto."""
    if letra.isalpha() and len(letra) == 1:
        return True
    return False

def palavra_acertada(palavra_formada = str, palavra_secreta = str) -> bool:
    return palavra_formada == palavra_secreta
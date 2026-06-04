import requests
import unicodedata

def obter_palavra() -> str:
    """Consome a api e puxa uma palavra aleatória. Limpa toda acentuação."""
    url = "https://api.dicionario-aberto.net/random"

    try:
        resposta = requests.get(url)
        if resposta.status_code == 200:
            dados = resposta.json()
            palavra_sorteada = dados['word']

            palavra_limpa = unicodedata.normalize('NFKD', palavra_sorteada).encode("ASCII", "ignore").decode("utf-8")
            return palavra_limpa.upper()
    except requests.exceptions.RequestException:
        print("Erro de conexão. Usando a palavra reserva...")

    return "MAQUIAVEL"
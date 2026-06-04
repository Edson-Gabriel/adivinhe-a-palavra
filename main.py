import os
from api_request import obter_palavra
from validacoes import entrada_valida, palavra_acertada

def jogar_forca():
    while True:
        os.system('cls')
        palavra_secreta = obter_palavra()
        letras_acertadas = ""
        tentativa = 0

        while True:
            letra_informada = input("Informe uma letra: ").upper()

            if not entrada_valida(letra_informada):
                print("Entrada inválida! Digite apenas uma letra.")

            if letra_informada in palavra_secreta:
                letras_acertadas += letra_informada

            palavra_formada = ""

            for letra_secreta in palavra_secreta:
                if letra_secreta in letras_acertadas:
                    palavra_formada += letra_secreta
                else:
                    palavra_formada += "*"

            print(f"PALAVRA FORMADA: {palavra_formada}")

            if palavra_acertada(palavra_formada, palavra_secreta):
                os.system('cls')
                print(f'Parabéns! Você acertou, a palavra era {palavra_secreta}, com {tentativa} tentativa(s)')
                break

            tentativa +=1

        while True:
            opcao = input("Quer continuar? [S/N] ").upper()[0]
            if opcao not in "SN":
                print("Opção inválida! S para SIM e N para Não")
            break
        if opcao == "N":
            break

if __name__ == "__main__":
    jogar_forca()
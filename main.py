import random

def mostrar_titulo():
    print("=== JOGO DE ADIVINHAÇÃO ===")
    print("Tente adivinhar um número de 1 a 100")


def jogar():
    numero_secreto = random.randint(1, 100)
    tentativas = 0
    acertou = False

    while acertou == False:
        chute = int(input("Digite seu palpite: "))
        tentativas = tentativas + 1

        if chute < numero_secreto:
            print("O número é MAIOR!")
        elif chute > numero_secreto:
            print("O número é MENOR!")
        else:
            print("Parabéns! Você acertou!")
            print("Tentativas:", tentativas)
            acertou = True


mostrar_titulo()
jogar()
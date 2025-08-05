def recebe_valor():
    valor = int(input("Digite um número: "))
    return valor

def verifica_par_ou_impar(valor):
    if valor % 2 == 0:
        return "O número é par."
    else:
        return "O número é ímpar."

def main():
    valor = recebe_valor()
    resultado = verifica_par_ou_impar(valor)
    print(resultado)

main()
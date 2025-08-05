def recebe_idade():
    idade = int(input("Digite a sua idade> "))
    return idade

def verifica_idade(idade):
    if idade <= 12:
        return "Criança"
    elif idade <= 18:
        return "Adolescente"
    else:
        return "Adulto"

def main():
    idade = recebe_idade()
    resultado = verifica_idade(idade)
    print(f"Você é um(a) {resultado}.")

main()
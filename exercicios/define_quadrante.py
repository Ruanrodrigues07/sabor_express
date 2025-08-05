def receber_valores():
    try:
        x = float(input("Digite o valor de x: "))
        y = float(input("Digite o valor de y: "))
        return x, y
    except ValueError:
        print("Por favor, insira valores numéricos válidos.")
        return receber_valores()
    
def valida_quadrante(x, y):
    if x > 0 and y > 0:
        return "O ponto está no primeiro quadrante."
    elif x < 0 and y > 0:
        return "O ponto está no segundo quadrante."
    elif x < 0 and y < 0:
        return "O ponto está no terceiro quadrante."
    elif x > 0 and y < 0:
        return "O ponto está no quarto quadrante."
    elif x == 0 and y != 0:
        return "O ponto está sobre o eixo Y."
    elif y == 0 and x != 0:
        return "O ponto está sobre o eixo X."
    else:
        return "O ponto está na origem."
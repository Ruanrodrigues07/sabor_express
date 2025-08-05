def recebe_usuario():
    usuario = input("Digite o seu usuário: ")
    return usuario

def recebe_senha():
    senha = input("Digite a sua senha: ")
    return senha

def verifica_usuario(usuario, senha):
    if usuario == "admin" and senha == "1234":
        return "Usuário autenticado com sucesso!"
    else:
        return "Usuário ou senha incorretos."
    
def main():
    usuario = recebe_usuario()
    senha = recebe_senha()
    resultado = verifica_usuario(usuario, senha)
    print(resultado)

main()
"Existe um Robo que sempre anda para frente, "
"e se caso ele encontre uma passagem, vire pro lado"

# Como fazemos isso? Usando IF e Else, estrutura de decisão
# Exemplo:

senha = int(input("Escolha uma senha: "))

verific = int(input("Qual a senha? "))

if senha == verific:
    print("A senha foi verificada: ", verific)
else:
    print("Tente de novo")
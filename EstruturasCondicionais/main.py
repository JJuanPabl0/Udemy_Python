"Existe um Robo que sempre anda para frente, "
"e se caso ele encontre uma passagem, vire pro lado"

# Como fazemos isso? Usando IF e Else, estrutura de decisão
# Exemplo:
try:
    senha = int(input("Escolha uma senha: "))
except ValueError:
    print("É necessario que seja um número e não uma letra!")
    senha_2 = int(input("Escolha uma senha: "))

verific = int(input("Qual a senha? "))

if senha == verific:
    print("A senha foi verificada: ", verific)
else:
    print("Tente de novo")
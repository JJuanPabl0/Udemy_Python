# Usuário escolhe qualquer senha
senha = int(input("Escolha uma senha: "))

# Variavel usada para confirmar a senha do usuário
verific = int(input("Qual a senha: "))

# If criado para validação da senha
if senha == verific:
    print("A senha foi verificada e está correta.")
else:
    print("A senha foi verificada e foi recusado!")
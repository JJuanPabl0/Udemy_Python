# -------------------------------------------------------------# 
# Recaptulação do Funcionamento do While

"""
O que acontece aqui?

2. contador começa em 1
3. O Python pergunta: 1 <= 5? ✅
4. Imprime 1
5. Soma +1 no contador
6. Repete até chegar em 5

contador = 1                                
while contador > 10:
    print(contador)
    contador += 1

print('Feliz aniversário!')    
"""

# -------------------------------------------------------------# 
# Verificação de Senha

"""senha_correta = 'python123'
tentativa = ''

print('Bem vindo! Por favor, digite sua senha.')

while tentativa != senha_correta:
    tentativa = input("Digite a senha: ")
    if tentativa != senha_correta:
        print("Senha incorreta! Por favor, tente novamente.")


print('Acesso liberado!')
"""

# -------------------------------------------------------------# 
# Usando break (parar o while)

while True:
    opcao = input("Digite 'sair' para parar: ")

    if opcao == 'sair':
        print('Erro')

print("Programa finalizado")


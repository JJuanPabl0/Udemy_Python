print("Bem Vindo ao Jogo RPG JPSYNC")
nome = str(input("Qual é o seu nome de usuário? "))
print("Você tem algumas opções:\n")
print("1. Ir para a Cabana")
print("2. Ir para a Floresta")
print("3. Sair do Jogo\n")

escolha = int(input("Escolha alguns dos números(1 a 3): "))

if escolha == 1:
    print(f"\n{nome} entrou na Cabana.")
    print("Assinale uma alternativa.\n")
    print("1. Pegar Espada no baú")
    print("2. Dormir")
    print("3. Sair da cabana")
    cabana = int(input("Escolha umas das opções acima: "))

elif escolha == 2:
    print(f"{nome} entrou dentro da Floresta")
elif escolha == 3:
    print("Saiu do Jogo.")
else:
    print("Escolha um número de 1 a 3 Por favor.")
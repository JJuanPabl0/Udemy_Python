valor1 = int(input("Digite um valor inteiro: "))
print(f"Valor inteiro digitado: {valor1}")

valor2 = int(input("Digite o segundo valor inteiro: "))
print(f"Valor inteiro digitado: {valor2}")

decisao = input("Deseja fazer a soma dos números y/n: ")

if decisao == "y":
    soma = valor1 + valor2
    print(soma)
else:
    print("Até a proxima!")


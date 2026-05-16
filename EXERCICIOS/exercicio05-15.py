from os import system as limptela
limptela('cls')
numero = int(input("Digite um número inteiro de 3 dígitos: "))
centena = numero // 100
dezena = (numero % 100) // 10
unidade = numero % 10
numero_invertido = (unidade * 100) + (dezena * 10) + centena
print(f"O número {numero} invertido é {numero_invertido}.")
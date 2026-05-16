from os import system as limptela
limptela('cls')
soma=0
number=None
# number=float(input('Qual numero voce deseja começar somando?\n:'))
while number!=0:
    number=float(input('Digite o proximo numero da soma\n:'))
    soma=soma+number
print(f'A soma atual é de {soma}')
    


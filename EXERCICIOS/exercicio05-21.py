from os import system as limptela
limptela('cls')
idade_=int(input('Qual é a sua idade?\n:'))
print(f'A sua verificação de idade eh\n:{idade_>=18 and idade_<=65}')
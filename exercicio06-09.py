from os import system as limptela
limptela('cls')
number1=float(input('Qual eh o primeiro numero?\n:'))
number2=float(input('Qual pe o segundo numero\n:'))
if number1>number2:
    print(f'O numero {number1} é o maior')
else:
    print(f'O numero {number2} é o maior')
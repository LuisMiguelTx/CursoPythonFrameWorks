# from os import system as lt6
# import math

# while True:

#     lt6('cls')  # no Linux/Mac use 'clear'

#     print('=====Calculadora Basica Malvexxx=====')

#     number1 = float(input('Digite o primeiro numero:\n: '))
#     number2 = float(input('Digite o segundo numero:\n: '))
#     number3 = float(input('Digite o terceiro numero:\n: '))
#     number4 = float(input('Digite o quarto numero:\n: '))

#     option = int(input(
#         'Qual operação voce deseja realizar?\n'
#         '[1].Adição\n'
#         '[2].Subtração\n'
#         '[3].Multiplicação\n'
#         '[4].Divisão\n'
#         '[5].Radiciação\n'
#         '[6].Potenciação\n: '
#     ))

#     if option == 1:
#         adiction = number1 + number2 + number3 + number4
#         print(f'O resultado da adição é {adiction}')

#     elif option == 2:
#         subtraction = number1 - number2 - number3 - number4
#         print(f'O resultado da subtração é {subtraction}')

#     elif option == 3:
#         multiply = number1 * number2 * number3 * number4
#         print(f'O resultado da multiplicação é {multiply}')

#     elif option == 4:
#         division = (number1 / number2) / (number3 / number4)
#         print(f'O resultado da divisão é {division}')

#     elif option == 5:
#         radiction1 = math.sqrt(number1)
#         radiction2 = math.sqrt(number2)
#         radiction3 = math.sqrt(number3)
#         radiction4 = math.sqrt(number4)

#         print(
#             f'A radiciação dos 4 numeros digitados são:\n'
#             f'Raiz1: {radiction1}\n'
#             f'Raiz2: {radiction2}\n'
#             f'Raiz3: {radiction3}\n'
#             f'Raiz4: {radiction4}'
#         )

#     elif option == 6:
#         expt = float(input('Qual expoente voce deseja usar?\n: '))

#         p1 = math.pow(number1, expt)
#         p2 = math.pow(number2, expt)
#         p3 = math.pow(number3, expt)
#         p4 = math.pow(number4, expt)

#         print(
#             f'A potenciação dos numeros digitados sao:\n'
#             f'Numero 1: {p1}\n'
#             f'Numero 2: {p2}\n'
#             f'Numero 3: {p3}\n'
#             f'Numero 4: {p4}'
#         )

#     else:
#         print('ERRO!!!')

#     continuar = input('\nDeseja continuar? [s/n]: ')

#     if continuar.lower() == 'n':
#         break
print('Exercicio especial do Luis Alberto!!!')
nick=input('Qual é seu nome?')
borny=int(input('Qual o dia que voce nasceu?\n:'))
month=int(input('Que mes voce nasceu?\n:'))
year=int(input('Qual ano voce nasceu?\n:'))
old=2026-year 
print(f'Bem vindo {nick} ao SENAI!!!')
print(f'Sua data de nascimento é {borny}/{month}/{year}.')
print(f'Atualmente voce possui {old} anos!!!')
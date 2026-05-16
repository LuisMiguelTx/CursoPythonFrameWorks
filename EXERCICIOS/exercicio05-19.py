from os import system as limptela
limptela('cls')
number=float(input('Digite um numero que voce acha que esta dentro dos parametros?\n:'))
print(f'O seu numero esta dentro dos meus parametros\n:{number>=10 and number<=20}')
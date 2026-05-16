from os import system as limptela
limptela('cls')
fatorial=1
number=int(input('Qual é o numero que voce deseja fazer o fatorial?\n:'))
for i in range(number, 0, -1):
    fatorial=fatorial*i
    print(f'O seu numero em fatorial é\n:{fatorial}')
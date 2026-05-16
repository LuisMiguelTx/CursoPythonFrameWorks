from os import system as limptela
limptela('cls')
print('===O resto é impar ou par?!===')
number=int(input('Qual é o numero que voce deseja saber se o resto é impar ou par?\n:'))
divisao_=number%2
print(f'O seu numero é par?\n:{divisao_==0}')
print('='*45)
print(f'O seu numero é impar?\n:{divisao_==1}')

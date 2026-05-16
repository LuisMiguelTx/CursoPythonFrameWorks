from os import system as limptela
limptela('cls')
number=int(input('Qual é o valor que voce deseja ter a tabuada dele?\n:'))
multiplicador=1
while multiplicador <=10:
    result=number*multiplicador
    print(f'{number}x{multiplicador}={result}')
    multiplicador+=1
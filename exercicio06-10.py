from os import system as limptela
limptela('cls')
print('===É impar ou par?===')
number=float(input('Qual é o numero que voce deseja saber'))
numbert=number%2
if numbert>0:
    print(f'O seu numero {number} é impar')
else:
    print(f'O seu numero {number} é par')
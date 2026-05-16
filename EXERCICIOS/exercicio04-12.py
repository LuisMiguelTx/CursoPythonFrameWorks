from os import system as limptela
limptela('cls')
peso=float(input('Qual é o seu peso em Kg?'))
altura=float(input('Qual é a sua altura em cm?'))
imc=(peso/(altura*altura))
print('o seu imc é de\n')
print(imc)

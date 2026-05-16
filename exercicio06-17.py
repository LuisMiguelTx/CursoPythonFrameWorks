from os import system as limptela
limptela('cls')
weight=float(input('Digite o seu peso corporal em Kilogramas\n:'))
height=float(input('Digite a sua altura em metros\n:'))
imc=weight/height
if imc<=18.5:
    print(f'O seu imc é {imc}\nIsso mostra que voce esta abaixo do peso ideal')
    print('='*45)
elif imc>18.5 and imc<24.9:
    print(f'O seu imc é de {imc}\nIsso mostra que voce esta no seu peso ideal')
    print('='*45)
elif imc>=25 and imc<=29.9:
    print(f'O seu imc é de {imc}\nIsso mostra que voce esta Sobrepeso!')
elif imc>=30:
    print(f'Voce esta OBESO!!!!!!!!!')
    print(f'Voce esta OBESO!!!!!!!!!')
    print(f'Voce esta OBESO!!!!!!!!!')
    print(f'Voce esta OBESO!!!!!!!!!')
    print(f'Voce esta OBESO!!!!!!!!!')
    print(f'Voce esta OBESO!!!!!!!!!')

from os import system as limptela
limptela('cls')
print('       ---GERADOR DE TABUADA 1 Á 10---')
number=int(input('Qual numero vc deseja obter a tabuada de 1 a 10?\n:'))
for i in range(1, 11):
    print(f'{number} X {i}={number*i}')
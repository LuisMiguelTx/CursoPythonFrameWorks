from os import system as limptela
limptela('cls')
numberc=int(input('Digite um numero que a contagem regressiva ira começar\n:'))
for i in range(numberc, 0, -1):
    print(i)
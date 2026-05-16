from os import system as limptela
limptela('cls')
mensagem_=input("Digite a mensagem que sera repetida: ")
numero_de_vezes=int(input("Digite o numero de vezes que ela sera repetida"))
resultado= numero_de_vezes   *   mensagem_
print(f'{resultado}')
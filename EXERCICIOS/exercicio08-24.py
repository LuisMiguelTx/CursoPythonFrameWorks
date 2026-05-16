from os import system as limptela
limptela('cls')
# palavra= 'paralelepipedo'
# for i in palavra:
#     print(i)
# Exemplo 2: Contando vogais em uma frase
frase = "Eu adoro programar em Python"
contador_de_vogais = 0
vogais = "aeiouAEIOU"
for i in frase:
  
    if i in vogais:
        contador_de_vogais += 1

print(f"\nA frase '{frase}' tem {contador_de_vogais} vogais.")
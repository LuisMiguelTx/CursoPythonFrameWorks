from os import system as limptela
limptela('cls')
dayweek=(input('Qual é o dia da semana?\n:'))
sabado=True
domingo=True
segunda=False
terca=False
quarta=False
quinta=False
sexta=False
print(f'A promoção de fim de semana é valida para hoje?\n:{dayweek=='sabado' or dayweek=='domingo'}')       
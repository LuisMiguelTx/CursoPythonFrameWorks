from os import system as limptela
limptela('cls')
note1=float(input('Qual eh a sua primeira nota?\n:'))
note2=float(input('Qual eh a sua segunda nota?\n:'))
note3=float(input('Qual eh a sua terceira nota?\n:'))
finalnote=(note1+note2+note3)/3
lownote=min(note1, note2, note3)
print(f'Voce esta aprovado?\n:{finalnote>=7 or lownote>3}')
from os import system as limptela
limptela('cls')
value_=int(input('Qual é o valor que deseja sacar?\n:'))
note50=value_/50
note20=value_/20
note10=value_/10
note5=value_/5
note2=value_/2
coin1=value_/1
print('='*45)
print('Opções de saque e quantidaes de notas a ser recebido')
print('='*45)
print(f'Valor para saque:{value_}')
print('='*45)
print(f'Opções de saque:\nNotas:\n50$\t\t20$\t10$\t5$\t2$\t1$')
print(f'{note50}\t\t{note20}\t{note10}\t{note5}\t{note2}\t{coin1}')


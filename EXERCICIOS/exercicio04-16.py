conta=float(input('Digite o valor da conta: '))
gorjeta=int(input('Qual é a porcentagem da Gorjeta ?:'))
valor_gorjeta=conta*(gorjeta/100)
conta_gorjeta=valor_gorjeta+conta
print(f'O valor da conta é\n{conta}')
print(f'O valor da gorjeta é de {valor_gorjeta}')
print(f'O valor da conta incluido com a Gorjeta é{conta_gorjeta}')

                                   
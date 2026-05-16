while True:
    print('---Menu---')
    print('1.Sacar')
    print('2.Depositar')
    print('3.Ver saldo')
    print('4.Exit')
    selecao=int(input('Qual opca voce deseja realizar???\n:'))
    if selecao==1:
        print('Opções de Saque...')
    elif selecao==2:
        print('Opções de Deposito...')
    elif selecao==3:
        print('O seu saldo é de...')
    elif selecao==4:
        print('Saindo do menu de operações...')
    else:
        while True:
            print('Error 403')
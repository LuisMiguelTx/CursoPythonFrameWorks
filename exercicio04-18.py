produto_1=input('Qual é o produto que deseja ter o recibo completo?')
quantidade_=int(input('Qual a quantidade desse produto?'))
preco_1=float(input('Qual o valor deste produto?'))
preco_total=quantidade_*preco_1
print(f'O preço total a ser pago pelo {produto_1} eh:')
print(f'{preco_total}')
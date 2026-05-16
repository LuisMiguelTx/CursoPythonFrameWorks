print('----Trip Calculator----')
print(40*'=')
distancia_=float(input('Qual é a distancia da viagem?\n:'))
consume_fuel=float(input('Qual é o consumo do teu carro em KM/L?\n:'))
price_fuel=float(input('Qual é o preco do combustivel por Litro?\n:'))
consumo_gas=(distancia_/consume_fuel)*price_fuel
print('='*45)
print(f'O valor gasto nesta viagem sera de\n:R${consumo_gas}')
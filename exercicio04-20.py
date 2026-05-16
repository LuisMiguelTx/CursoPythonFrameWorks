distancia=float(input('Qual é a distancia total da viagem em KM?\n:'))
velocidade_med=float(input('Qual sera a velocidade media em Km/h?\n:'))
consumo_carro=float(input('Qual eh o consumo do carro em KM/L\n:'))
temp_estimado=distancia/velocidade_med
quantidade_gas=consumo_carro*distancia
print('='*30)
print('Tempo Estimado\t\tGas Necessaria')
print(f'{temp_estimado}\t                \t{quantidade_gas}')
print('Obrigado por usar nossos serviços')

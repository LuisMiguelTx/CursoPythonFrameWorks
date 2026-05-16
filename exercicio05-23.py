# Pede os dados da compra
valor_compra = float(input("Digite o valor total da compra: R$ "))
estado = input("Digite a sigla do seu estado (UF): ").upper() # .upper() para garantir que seja maiúscula

# A primeira condição composta: (valor > 100 E estado é SP)
condicao_sp = valor_compra > 100.00 and estado == "SP"

# A segunda condição: valor > 250
condicao_outros_estados = valor_compra > 250.00

# O frete é grátis se a primeira OU a segunda condição for verdadeira
tem_frete_gratis = condicao_sp or condicao_outros_estados

print(f"O cliente tem direito a frete grátis? {tem_frete_gratis}")
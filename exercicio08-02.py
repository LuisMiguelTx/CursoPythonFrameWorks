contador = 0
while contador < 10:
    contador += 1
    
    if contador == 7:
        print("(Pulando o 7...)")
        continue # Pula para a próxima iteração, ignorando o print abaixo
        
    print(f"Número: {contador}")
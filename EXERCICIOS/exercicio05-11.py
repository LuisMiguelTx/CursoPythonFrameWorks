total_segundos = int(input("Digite a quantidade total de segundos: "))
horas = total_segundos // 3600
segundos_restantes = total_segundos % 3600
minutos = segundos_restantes // 60
segundos_finais = segundos_restantes % 60
print(f"{total_segundos} segundos é igual a {horas}h {minutos}m {segundos_finais}s.")
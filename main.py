nome = (input("Seu nome: "))
trabalho = (input("Seu trabalho: "))
horas = float(input("Horas trabalhadas por semana: "))
valor = float(input("Valor por hora: "))

somahora = valor * 31
somasemana = somahora * 4

print(f"{nome} trabalhando como {trabalho}, recebe por hora {valor}, por semana {somahora} e por mes {somasemana}")
def calcular_dobro(num):
    return num * 2

def calcular_triplo(num):
    return num * 3

def calcular_metade(num):
    return num / 2



num = float(input("Digite um número: "))

dobro = calcular_dobro(num)
triplo = calcular_triplo(num)
metade = calcular_metade(num)

print(f"\nDobro: {dobro}")
print(f"Triplo: {triplo}")
print(f"Metade: {metade}")
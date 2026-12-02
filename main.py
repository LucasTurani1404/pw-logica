num1 = float(input("Digite um número: "))
num2 = float(input("Digite outro número: "))

soma = num1 + num2
subs = num1 - num2
mult = num1 * num2

print(f"\nSoma: {soma}")
print(f"\nSubtração: {subs}")
print(f"\nMultiplicação: {mult}")

if num2 != 0:
    divisao = num1 / num2
    print(f"Divisão: {divisao}")
else:
    print("Divisão: Não é possivel dividir por zero.")
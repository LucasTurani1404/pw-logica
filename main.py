produto1 = input("Digite o nome de 1 produto: ")
preco1 = float(input(f"Digite o Preço do primeiro: R$ "))
quantos1 = float(input(f"Quantos produtos? "))
total1 = preco1 * quantos1

produto2 = input("Digite o nome de outro produto: ")
preco2 = float(input(f"Digite o Preço do segundo: R$ "))
quantos2 = float(input(f"Quantos produtos? "))
total2 = preco2 * quantos2

produto3 = input("Digite o nome de outro produto: ")
preco3 = float(input(f"Digite o Preço do terceiro: R$ "))
quantos3 = float(input(f"Quantos produtos? "))
total3 = preco3 * quantos3

total_compra = total1 + total2 + total3
print("\n--- RESUMO DA COMPRA ---")
print(f"{produto1} ({quantos1} X ): R$ {total1:.2f}")
print(f"{produto2} ({quantos2} X ): R$ {total2:.2f}")
print(f"{produto3} ({quantos3} X ): R$ {total3:.2f}")
print(f"\nValor total de toda a compra: R$ {total_compra:.2f}")

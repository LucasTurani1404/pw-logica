agenda = {}

agenda["Ana"] = "51 99999-1111"
agenda["Bruno"] = "51 88888-2222"
agenda["Tubas"] = "51 77777-3333"

print("Telefone de Ana ", agenda["Ana"])
print("Telefone de Diego: ", agenda.get("Diego", "Não cadastrado"))

agenda["Bruno"] = "51 88888-2226"

del agenda["Tubas"]

print("\n===== AGENDA =====")
for nome, telefone in agenda.items():
    print(f"{nome}: {telefone}")
    
print(f"\nTotal de contatos: {len(agenda)}")

if "Ana" in agenda:
    print("Ana está na agenda.")
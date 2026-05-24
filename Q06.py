qtn_horas = int(input("Digite quantas horas serão registradas: "))
print("-----------------")

i = 1
producao_total = 0

while i <= qtn_horas:
    pecas = int(input(f"Quantidade de peças produzidas na hora {i}: "))
    producao_total += pecas
    i += 1
    
print("-----------------")
print("Produção total: ", producao_total)
print("Produção média por hora: ", producao_total / qtn_horas)
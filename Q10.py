orcamento_max = float(input("Orçamento máximo: "))
total_gastos = 0

while True:
    gastos = float(input("Gastos: "))
    if gastos < 0:
        print("Entrada interrompida (gasto negativo).")
        break
        
    total_gastos += gastos

    if total_gastos > orcamento_max:
        print("O orçamento máximo foi excedido!")
        break

print(f"Total gasto: R$ {total_gastos}")
print(f"Orçamento restante: R$ {orcamento_max - total_gastos}")

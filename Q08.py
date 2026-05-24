inicio = int(input("Inicio: "))
fim = int(input("Fim: "))

print(f"Números pares entre {inicio} e {fim}")

while inicio <= fim:
    if inicio % 2 == 0:
        print(inicio, end=" ")
    
    inicio += 1
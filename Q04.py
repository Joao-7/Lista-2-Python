while True:
    idade = int(input("Informe sua idade: "))
    if idade >= 0 and idade <= 150:
        print("Idade válida!")
        break
    else:
        print("Idade inválida, tente novamente!")

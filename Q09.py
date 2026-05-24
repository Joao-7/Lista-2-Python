while True:
    print("1. Somar dois núemeros")
    print("2. Subtrair dois números")
    print("3. sair")
    opcao = int(input("Escolha uma opção (1-3): "))
    print()

    if opcao == 1:
        num1 = float(input("Digite o primeiro número: "))
        num2 = float(input("Digite o segundo número: "))
        print("Soma:", num1 + num2)
        print()
        
    elif opcao == 2:
        num1 = float(input("Digite o primeiro número: "))
        num2 = float(input("Digite o segundo número: "))
        print("Subtração:", num1 - num2)
        print()
        
    elif opcao == 3:
        print("Saindo...")
        break
    
    else:
        print("Opção inválida, tente novamente!")
        print()

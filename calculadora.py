erro = True

while erro:
    num1 = float(input("Digite o 1º Número: "))
    num2 = float(input("Digite o 2º Número: "))
    operacao = input("Escolha uma operação matemática (+, -, *, /): ")

    if operacao == "+":
        resultado = num1 + num2
        print(f"O resultado da conta {num1}+{num2}={resultado}")
        erro = False
    elif operacao == "-":
        resultado = num1 - num2
        print(f"O resultado da conta {num1}-{num2}={resultado}")
        erro = False
    elif operacao == "*":
        resultado = num1 * num2
        print(f"O resultado da conta {num1}*{num2}={resultado}")
        erro = False
    elif operacao == "/":
        if num2 == 0:
            print("Não é possivel dividir por 0!")
        else:
            resultado = num1 / num2
            print(f"O resultado da conta {num1}/{num2}={resultado}")
            erro = False
    else:
        print("Opção Inválida!")
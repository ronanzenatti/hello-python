escolha = 10

while escolha != 0:
    print ("MENU DO SISTEMA")
    print ("Escolha um número:")
    print ("   1. Cacular dois números")
    print ("   2. Saber sobre o tempo")
    print ("   3. Encerrar o programa")
    escolha = int(input("Digite o número desejado: "))

    if escolha == 3:
        escolha = 0
        print("Obrigado! Até mais! Adeus! Boa viagem!")
    elif escolha < 1 or escolha > 3:
        print("Opção inválida! Escolha uma opção disponivel")
        escolha = 10
    elif escolha == 1:
        # Aqui vai um código de calculadora
        print("Eu devia saber calcular...")
    elif escolha == 2:
        tempo = input("Como está o céu?")
        print("O céu está:", tempo)
    else:
        print("Algo deu errado...")
        
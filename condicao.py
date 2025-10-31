num1 = int(input("Digite um número de 0 a 10"))
erro = False # Cria a variavel fora do IF para que possa ser utilizada depois

# Verifica se o número está dentro do esperado:
if num1 < 0:
    print("ERRO: Informe um número maior ou igual a 0!")
    erro = True

if num1 > 10:
    print("ERRO: Informe um número menor ou igual a 10!")
    erro = True

if erro:
    print("Valor inválido, nada pode ser realizado")
else:
    print("Parabéns! Você sabe ler!")
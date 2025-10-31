# No python lemos o terminal com input("Mensagem ao usuário")
# O resultado deve ser guardado em uma variavel
# input() sempre retorna str
retorno = input("Digite algo: ")
print(type(retorno))
print("Você digitou:\n"+ retorno)

num1 = input("Digite um número")
num2 = float(input("Digite um segundo número"))

soma = float(num1) + num2
print("Soma:", soma)

num1 = float(num1)
sub = num1 - num2
print("Subtração:", sub)
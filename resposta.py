num1 = int(input("Digite um número de 0 a 10"))

if num1 < 0 or num1 > 10:
    print("ERRO: Informe um número maior que 0 e menor que 10!")
else:
    print("Parabéns! Você sabe ler!")

nota = float(input("Digite a nota do aluno:\n"))
frequencia = int(input("Digite a porcentagem de frequência: ").replace('%', ''))

if frequencia < 75:
    print("Aluno REPROVADO!")

elif nota < 6 and frequencia >= 75:
    print("Aluno REPROVADO, porém com condição ESPECIAL de estudos!")
elif nota == 10:
    print("Aluno APROVADO, este é um Gênio!")
else:
    print("Aluno APROVADO!")



n1 = int(input("Digite o primeiro número inteiro: "))
n2 = int(input("Digite o segundo número inteiro: "))

print("Escolha uma operação:")
print("+ - Soma")
print("- - Subtração")
print("* - Multiplicação")
print("/ - Divisão")

opcao = input("Digite o caractere da operação: ")

if opcao == "+":
    resultado = n1 + n2
    print("Resultado:", resultado)
elif opcao == "-":
    resultado = n1 - n2
    print("Resultado:", resultado)
elif opcao == "*":
    resultado = n1 * n2
    print("Resultado:", resultado)
elif opcao == "/":
    if n2 != 0:
        resultado = n1 / n2
        print("Resultado:", resultado)
    else:
        print("Não é possível dividir por zero.")
else:
    print("Opção inválida.")

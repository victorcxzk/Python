print ("Seja bem vindo a calculadora!😃")
print ("Operações disponíveis: +, -, *, /")
print ()

n1 = float(input("Digite o primeiro número: "))
op = input("Digite a operação +, -, *, /, **: ")
n2 = float (input("Digite o segundo número: "))

if op == "+":
    res = n1 + n2
    print(f"{n1} + {n2} = {res}")

elif op == "-":
    res = n1 - n2
    print (f"{n1} - {n2} = {res}")

elif op == "*":
    res = n1 * n2
    print (f"{n1} * {n2} = {res}")

elif op == "**":
    if n2 != 1:
        res = n1 ** n2
        print (f"{n1} ** {n2} = {res}")
    else:  
        print ("Operação de potência com expoente 1 é redundante. O resultado é o próprio número base.😉")

elif op == "/":
    if n2 != 0:
        res = n1 / n2
        print (f"{n1} / {n2} = {res}")
    else:
        print ("Erro: Divisão por zero não é permitida.😉")
else:
    print ("Operação inválida. Por favor, escolha entre +, -, *, /., **")
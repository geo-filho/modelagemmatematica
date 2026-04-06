a = float(input("Digite o valor de a: "))
b = float(input("Digite o valor de b: "))
c = float(input("Digite o valor de c: "))

if (a == 0):
    print("Nao e uma equacao do 2 grau")
else:
    soma = -b / a
    produto = c / a

    print("Soma das raizes:", soma)
    print("Produto das raizes:", produto)
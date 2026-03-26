#DECLARAR GLOBAL
n1:0
n2:0
n3:0
n4:0
#INICIO
def calcular():
    global n1, n2, n3, n4
    if n4< n1:
        print("Ordem crescente: ", n4, n1, n2, n3)
    elif n4 < n2:
        print("Ordem crescente: ", n1, n4, n2, n3)
    elif n4 < n3:
        print("Ordem crescente: ", n1, n2, n4, n3)
    else:
        print("Ordem crescente: ", n1, n2, n3, n4)
def main():
    global n1, n2, n3, n4
    n1 = float(input("Digite o primeiro numero: "))
    n2 = float(input("Digite o segundo numero: "))
    n3 = float(input("Digite o terceiro numero: "))
    n4 = float(input("Digite o quarto numero: "))
    calcular()
main()
#FIM
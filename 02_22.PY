#DECLARAR VARIAVEIS
n1:0
n2:0
#INICIO
def calcular():
    global n1, n2
    if n1 < n2:
        print("Ordem crescente: ", n1, n2)
    else:
        print("Ordem crescente: ", n2, n1)
def main():
    global n1, n2
    n1 = float(input("Digite o primeiro numero: "))
    n2 = float(input("Digite o segundo numero: "))
    calcular()
main()
#FIM
#DECLARAR GLOBAL
m1:0
n2:0
maior:0
#INICIO
def calcular():
    global n1, n2, maior
    if m1 > n2:
        maior = m1
    else:
        maior = n2
def main():
    global m1, n2, maior
    m1 = float(input("Digite o primeiro numero: "))
    n2 = float(input("Digite o segundo numero: "))
    calcular()
    print("O numero maior é: ",maior)
main()
#FIM
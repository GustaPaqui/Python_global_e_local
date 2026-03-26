#DECLARAR GLOBAL
m1:0
n2:0
diferenca:0
#INICIO
def calcular():
    global n1, n2, diferenca
    if m1 > n2:
        maior = m1
        menor = n2
    else:
        maior = n2
        menor = m1
    diferenca = maior - menor
def main():
    global m1, n2, diferenca
    m1 = float(input("Digite o primeiro numero: "))
    n2 = float(input("Digite o segundo numero: "))
    calcular()
    print("A diferença entre os numeros é: ",diferenca)
main()
#FIM
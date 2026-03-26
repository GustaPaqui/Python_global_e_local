#Declarar Global
n1:0
n2:0
#INCIO
def calcular():
    global n1, n2
    if n1 > n2:
        if n1 % n2 == 0:
            print("O numero ", n1, " é multiplo de ", n2)
        else:
            n2 % n1 == 0
            print("O numero ", n2, " é multiplo de ", n1)
def main(): 
    global n1, n2
    n1 = float(input("Digite o primeiro numero: "))
    n2 = float(input("Digite o segundo numero: "))
    calcular()
main()
#FIM
#Declarar global
n1:0
#INCIO
def calcular():
    global n1
    if n1 % 2 == 0 and n1 % 3 == 0:
        print("O numero é divisivel por 2 e por 3")
    else:    print("O numero não é divisivel por 2 e por 3")
def main():
    global n1
    n1 = float(input("Digite um numero: "))
    calcular()
main()
#FIM
        
import math
#DECLARAR GLOBAL
a:0
b:0
c:0
delta:0
raiz1:0
raiz2:0
#INICIO
def calcular():
    global a, b, c, delta, raiz1, raiz2
    delta = b**2 - 4*a*c
    if delta < 0:
        print("A equação não possui raízes reais.")
    elif delta == 0:
        raiz1 = -b / (2*a)
        print("A equação possui uma raiz real: ", raiz1)
    else:
        raiz1 = (-b + math.sqrt(delta)) / (2*a)
        raiz2 = (-b - math.sqrt(delta)) / (2*a)
        print("A equação possui duas raízes reais: ", raiz1, " e ", raiz2)
def main():
    global a, b, c
    a = float(input("Digite o valor de a: "))
    b = float(input("Digite o valor de b: "))
    c = float(input("Digite o valor de c: "))
    calcular()
main()
#FIM
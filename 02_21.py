#DECLARAR GLOBAL
m1:0
n2:0
n3:0
n4:0
media:0
#INICIO
def calcular():
    global m1, n2, n3, n4, media
    media = (m1 + n2 + n3 + n4) / 4
    print("A média é: ", media)
    if media >= 6:
        print("APROVADO")
    else: 
        if media >= 3:
            print("EXAME")
        else:
            print("RETIDO")
def main():
    global m1, n2, n3, n4
    m1 = float(input("Digite a primeira nota: "))
    n2 = float(input("Digite a segunda nota: "))
    n3 = float(input("Digite a terceira nota: "))
    n4 = float(input("Digite a quarta nota: "))
    calcular()
main()
#FIM
#Declarar global
preçoa:0
preçon:0
vendam:0
#inicio
def calcular(preçoa, vendam):
    if vendam <500 and preçoa <30.00:
        preçon = preçoa * 1.10
        print("O preço novo do produto é: ",preçon)
    elif vendam >=500 and vendam < 1000 and preçoa >= 30 and preçoa < 80:
        preçon = preçoa * 1.15
        print("O preço novo do produto é: ",preçon)
    elif vendam >= 1000 and preçoa >= 80.00:
        preçon = preçoa * 0.95
        print("O preço novo do produto é: ",preçon)
    else:
        preçon = preçoa
        print("O preço do produto permanece o mesmo: ",preçon)
def main():
    preçoa = float(input("Digite o preço atual do produto: "))
    vendam = float(input("Digite o número de vendas do produto: "))
    calcular(preçoa, vendam)
main()
#fim
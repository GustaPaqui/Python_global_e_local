#Declarar Global
investimento = 0
valor = 0
valornovo = 0
#INICIO
def calcular(tipo, valor):
    if tipo == 1:
        resultado = valor * 1.03
        print("O valor do investimento na poupança é: ", resultado)
        return resultado
    elif tipo == 2:
        resultado = valor * 1.05
        print("O valor do investimento no fundo de renda fixa é: ", resultado)
        return resultado
    else:
        print("Tipo de investimento inválido")
        return 0
def main():
    global investimento, valor
    investimento = float(input("Digite o tipo de investimento (1- poupança, 2- fundo de renda fixa): "))
    valor = float(input("Digite o valor do investimento: "))
    calcular(investimento, valor)
main()
#FIM
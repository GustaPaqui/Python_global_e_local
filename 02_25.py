#Declarar Global
HHinicio:0
MMinicio:0 
HHfinal:0
MMfinal:0
duracao:0
#inicio
def calcular():
    global HHinicio, MMinicio, HHfinal, MMfinal, duracao
    HHinicio * 60 + MMinicio
    HHfinal * 60 + MMfinal
    duracao = HHfinal * 60 + MMfinal - (HHinicio * 60 + MMinicio)
    if duracao < 0:
        duracao = duracao + 24 * 60
    print("A duracao do jogo é: ",duracao // 60,"horas e",duracao % 60,"minutos")
def main():
    global HHinicio, MMinicio, HHfinal, MMfinal
    HHinicio = int(input("Digite a hora de inicio: "))
    MMinicio = int(input("Digite os minutos de inicio: "))
    HHfinal = int(input("Digite a hora de termino: "))
    MMfinal = int(input("Digite os minutos de termino: "))
    calcular()
main()
#fim
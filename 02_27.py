#Declarar Global
nvoltas:0
mpercurso:0
tempo:0
tempoh:0
vmedia:0
#inicio
def calcular(voltas, percurso, tempo):
    mpercurso = voltas * percurso
    mpercurso = mpercurso / 1000
    tempoh = tempo / 60
    vmedia = mpercurso / tempoh 
    print("A velocidade media é: ",vmedia," km/h")
def main():
    nvoltas = float(input("Digite o numero de voltas: "))
    mpercurso = float(input("Digite a distancia do percurso: "))
    tempo = float(input("Digite o tempo em minutos: "))
    calcular(nvoltas, mpercurso, tempo)
main()
#fim
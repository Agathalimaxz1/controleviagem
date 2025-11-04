from tabulate import tabulate
lista = []
def registra_viagem(lista_viagem):
    nome = input("Digite o nome do motorista: ")
    destino = input("Digite o seu destino: ")
    distancia = float(input("Digite a distancia pecorrida: "))
    valor = int(input("Digite o valor gasto em combustível: "))
    consumo = distancia/valor
    lista_viagem = {"motorista": nome , "destino": destino, "distancia": distancia, "gasto": valor, "consumo":
consumo }

    


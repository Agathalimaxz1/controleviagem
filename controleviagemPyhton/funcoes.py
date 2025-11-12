from tabulate import tabulate
# lista = []
def registra_viagem(lista_viagem):
    nome = input("Digite o nome do motorista: ")
    destino = input("Digite o seu destino: ")
    distancia = float(input("Digite a distancia pecorrida: "))
    valor = int(input("Digite o valor gasto em combustível: "))
    consumo = distancia/valor
    viagem = {"motorista": nome , "destino": destino, "distancia": distancia, "gasto": valor, "consumo":
consumo }
    lista_viagem.append(viagem)

def exibirviagem (lista_viagem):
    tabela = [[v["nome"], ["destino"], v["distancia"], v["valor"], v["consumo"], v["viagem"]] for v in lista_viagem]
    print(tabulate(tabulate, headers=["Motorista", "Destino", "Distancia", "valor", "Consumo", "viagem"]))
    
def buscarmotorista(lista_viagem):
    nome = input("digte o seu nome: ")
    lista = []
    for n in lista_viagem:
        if n ["nome"] == nome:
            lista.append(nome)
    print(lista)

def viagemcara(lista_viagem):
    viagem = max(v["valor"] for v in lista_viagem)
    print(v)

def mediaconsumo(listaViagens):
    



    
  




    


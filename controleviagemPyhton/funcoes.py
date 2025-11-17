import tabulate
# lista = []
def registra_viagem(lista_viagem):
    nome = input("Digite o nome do motorista: ")
    destino = input("Digite o seu destino: ")
    distancia = float(input("Digite a distancia pecorrida: "))
    valor = int(input("Digite o valor gasto em combustível: "))
    consumo = distancia/valor
    viagem = {"motorista": nome, "destino": destino, "distancia": distancia, "gasto": valor, "consumo":
consumo }
    lista_viagem.append(viagem)

def exibirviagem (lista_viagem):
    tabela = [[v["nome"], v["destino"], v["distancia"], v["valor"], v["consumo"], v["viagem"]] for v in lista_viagem]
    print(tabulate(tabela, headers=["Nome", "Destino", "Distancia", "valor", "Consumo", "viagem"]))
    
def buscarmotorista(lista_viagem):
    nome = input("digte o nome do motorista: ")
    lista = []
    for n in lista_viagem:
        if n["motorista"] == nome:
            lista.append(n)
    return print(lista)

def viagemcara(lista_viagem):
    viagem = max(viagem["valor"] for viagem in lista_viagem)
    print(viagemcara)

def mediaconsumo(lista_viagem):
    viagem = (viagem["valor"] for viagem in lista_viagem)
    print(mediaconsumo)
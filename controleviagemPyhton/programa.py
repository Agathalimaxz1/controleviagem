from funcoes import *
lista = []
while True:
    menuinterativo = ('''
       VIAGEM
    [1]: Registrar nova viagem 
    [2]: Exibir todas as viagens
    [3]: Buscar viagens por motorista
    [4]: Exibir viagem mais cara
    [5]: Média geral de consumo
    [0]: Sair
       
       ''')
    opcao = input("escolha sua opção: ")
    if opcao == "1":
        registra_viagem(lista)
    elif opcao == "2":
        exibirviagem(lista)
    elif opcao == "3":
        buscarmotorista(lista)
    elif opcao == "4":
        viagemcara(lista)
    elif opcao == "5":
        mediaconsumo(lista)
    elif opcao == "0":
        print("VOCÊ SAIU DO PROGRAMA")
        break

   
    
   
   
    


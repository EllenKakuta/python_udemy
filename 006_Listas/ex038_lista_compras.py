'''
Exercício: Lista de Compras

Crie um programa em Python que permita ao usuário adicionar itens a uma lista de compras. O programa deve exibir um menu com as seguintes opções:
    1- Adicionar item a lista
    2- Remover item da lista
    3- Exibir lista de compras
    4- Sair
O programa deve continuar executando até que o usuário escolha a opção 4 sair
'''
lista=[]
def adiciona(item):
    lista.append(item)
    print(f'{item} adicionado a lista')
    return lista

def remove(item):
    if item in lista:
        lista.remove(item)
        print(f'Item: {item} removido da lista')
    else:
        print(f'Item não encontrado na lista ')
    return lista

def exibe():
    if not lista:
        print(f'A lista está vazia..')
    else:
        for item in lista:
            print(f'Itens da lista\n-> {item}')


while True:
    print()
    menu=int(input('MENU LISTA DE COMPRAS\n1- Adicionar item\n2- Remover item\n3- Exibir lista de compras\n4- Sair\n>>> '))
    if menu==4:
        print(f'Saindo..')
        break
    elif menu==1:
        item=str(input(f'Informe o item a ser inserido na lista: ')).capitalize()
        adiciona(item)
    elif menu==2:
        if not lista:
            print(f'A lista está vazia..')
        else:
            item=str(input(f'Informe o item a ser removido da lista: ')).capitalize()
            remove(item)
    elif menu==3:
        exibe()
    else:
        print(f'Opção inválida..')
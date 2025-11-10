'''
Objetivo: Criar um programa para gerenciar uma lista de contatos utilizando dicionários em Python
Descrição: Desenvolva uma aplicação de agenda telefônica que permita ao usuário:
    1-Adicionar contato
    2-Alterar contato
    3-Remover contato
    4-Listar contatos
    5-Sair
'''
import time 
contato={}
def menu():
    print(f'-'*20)
    print(f'AGENDA TELEFÔNICA')
    print(f'-'*20)
    print(f'1- Adicionar contato')
    print(f'2- Alterar contato')
    print(f'3- Remover contato')
    print(f'4- Listar contatos')
    print(f'5- Sair')
    print(f'-'*20)

def adiciona_contato():
    nome=str(input('Informe o nome: '))
    telefone=str(input('Informe o telefone: '))
    contato['nome']=nome.title()
    contato['telefone']=telefone
    return contato


def atualiza_contato():
    if not contato:
        print(f'Lista telefônica vazia..\n')  
        time.sleep(1)
    else:
        nome=str(input('Informe o nome do contato a ser atualizado: ')).title() 
        for k,v in contato.items():
            if nome!=contato[v]:
                print(f'Contato não encontrado')
                break
            else:
                novo_nome=str(input('Informe o novo nome (mantenha em branco caso queira manter o nome atual): ')).title()
                if novo_nome=='':
                    n[0]=nome
                else:
                    n[0]=novo_nome
            novo_telefone=str(input(f'Informe no novo telefone (mantenha em branco caso queira manter o telefone atual): '))
            if novo_telefone=='':
                n[1]=n[1]
            else:
                n[1]=novo_telefone
    return contato
        
      
def lista_contato():
    if not contato:
        print(f'\nLista telefônica vazia...\n')
        time.sleep(1)
    else:
        for k.v in contato:
            print(f'Nome: {v[0]}\nTelefone: {v[1]}\n')

while True:
    menu()
    opcao=int(input(f'Escolha uma opção: >>>  '))
    if opcao==1:
       adiciona_contato()
    elif opcao==2:
        atualiza_contato()
    elif opcao==4:
        lista_contato()
    elif opcao==5:
        print(f'Finalizando...')
        break
    else:
        print(f'Opção inválida')

print(contato)
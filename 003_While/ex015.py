#CAIXA ELETRÔNICO

saldo=0

while True:
    print('\nCaixa eletrônico')
    print(f'1- Verificar Saldo\n2- Depositar Dinheiro\n3- Sacar Dinheiro\n4 -Sair')
    escolha=int(input('Escolha uma oção: '))
    if escolha==4:
        print('Volte Sempre')
        break
    elif escolha ==1:
        print(f'Seu saldo atual é R${saldo:.2f}')
    elif escolha ==2:
        deposito=float(input('Informe o valor a ser depositado: R$'))
        if deposito >0:
            saldo+=deposito
            print(f'Depósito realizado com sucesso')
        else:
            print('Valor inválido!')
    elif escolha==3:
        saque=float(input('Valor do saque: R$'))
        if saque <0 or saque > saldo:
            print(f'Valor inválido ou saldo insuficiente.')
        else:
            saldo-=saque
            print(f'Aguarde a contagem das notas.. Saque realizado com sucesso')
    else:
        print('Opção inválida')
    
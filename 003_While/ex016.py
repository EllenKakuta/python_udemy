#CALCULADORA SIMPLES

while True:
    print(f'\nCalculadora Simples')
    print(f'1- Adição\n2- Subtração\n3- Multiplicação\n4- Divisão\n5- Sair')
    menu=int(input('Escolha a operação desejada: '))
    if menu==5:
        print(f'Finalizando calculadora...')
        break
    n1=float(input(f'Digite o primeiro número: '))
    n2=float(input(f'Informe o segundo número: '))
    if menu==1:
        soma=n1+n2
        print(f'Resultado: {soma:.2f}')
    elif menu==2:
        subtrai=n1-n2
        print(f'Resultado: {subtrai:.2f}')    
    elif menu==3:
        multiplica=n1*n2
        print(f'Resultado: {multiplica:.2f}')    
    elif menu==4:
        if n2>0:
            divide=n1/n2
            print(f'Resultado: {divide:.2f}')
        else: 
            print(f'Erro: Divisão por ZERO')
    else:
        print(f'Opção inválida')
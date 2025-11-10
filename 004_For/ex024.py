numero=int(input(f'Informe um número inteiro não negativo: '))
if numero <=0:
    print('Número inválido, necessário que o número seja positivo')
else:
    fatorial=1
    for n in range(1,numero+1):
        fatorial*=n    
    print(f'O fatorial de {numero} é {fatorial}')
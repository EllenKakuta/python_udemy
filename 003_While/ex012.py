numero = int(input('Informe um número (0 encerra o programa): '))
soma=0
while True:
    if numero==0:
        print(f'A soma dos números digitados é {soma}')
        break
    else:
        soma+=numero
        numero=int(input(f'Informe um novo número (0 encerra o programa):'))
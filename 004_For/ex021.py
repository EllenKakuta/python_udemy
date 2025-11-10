#SOMA DOS QUADRADOS

numero=int(input(f'Informe um número: '))
soma=0
for n in range (1,numero+1):
    quadrado=n**2
    print(f'Quadrado de {n}: {quadrado}')
    soma+=quadrado
print(f'A soma total dos quadrados de 1 a {numero} é {soma}')
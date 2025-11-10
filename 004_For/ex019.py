#SOMA DE NÚMEROS PARES

numero=int(input('Informe um número inteiro: '))
pares=0
for n in range (1,numero+1):  
    if n%2==0:   
        pares+=n
        # print(pares)
print(f'A soma de todos os números pares de 1 a {numero} é {pares}')

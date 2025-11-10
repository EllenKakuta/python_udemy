maior=0
while True:
    numero=int(input('Informe um número: '))
    if numero <0:
        break
    if numero >=0:
        if numero > maior:
            maior=numero
print(f'O maior número digitado é {maior}')
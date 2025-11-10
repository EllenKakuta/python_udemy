'''
Instruções:
Crie uma matriz 3x3 chamada matriz com os seguintes valores:
1, 2, 3
4, 5, 6
7, 8, 9

Represente essa matriz como uma lista de listas.
1- Acesse e imprima o valor localizado na segunda linha e terceira coluna (deve ser o número 6)
2- Utilizando loops aninhados, calcule e imprima a soma de todos os valores presentes na matriz (45)
3- Usando loops aninhados, imprima a matriz linha por linha, e cada elemento separado por uma tabulação (\t)
1   2   3
4   5   6
7   8   9
'''
matriz=[
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
#2
valor=matriz[1][2]
print(f'Valor na segunda linha e terceira coluna: {valor}')

#3
soma=0
for linha in matriz:
    for numero in linha:
        soma+=numero
print(f'Soma dos valores da matriz: {soma}')

#4
for linha in matriz:
    for numero in linha:
        print(f'{numero}',end='\t')
    print()

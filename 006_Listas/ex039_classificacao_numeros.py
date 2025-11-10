'''
Instruções:
- Peça ao usuário para inserir 5 números inteiros, um por um
- Armazene esses números em uma lista
- Classifique os números na lista em ordem crescente
- Imprima a lista classificada

Requisitos:
- Utilize um loop (for ou while) para coletar os números do usuário
- Utilize o método append() da lista para adicionar cada número a lista
- Utilize o método sort() da lista para classificar os números
'''
lista_numeros=[]
for n in range(5):
    n=int(input(f'Informe um número: '))
    lista_numeros.append(n)
lista_numeros.sort()
print(f'Lista de números digitados em ordem crescente: {lista_numeros}')
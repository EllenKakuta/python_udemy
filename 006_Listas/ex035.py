'''
Instruções:
- Dada a lista valores=[23,45,67,89,12,56,78,90,34,56], determine e imprima o número de elementos na lista usando a função len()
- Ainda utilizando a lista de valores, encontre e imprima o maior e o menor valor presente na lista usando as funções max() e min()
- Calcule e imprima a soma de todos os elementos na lista valores usando a função sum()
- Crie uma lista de pesos com os seguinte valores: 58.5,63.2,71.3,69.4,68.2
- Calcule e imprima a média dos pesos usando as funções sum() e len()
'''

valores=[23,45,67,89,12,56,78,90,34,56]
print(f'Lista de valores: {valores}')
elementos=len(valores)
print(f'A lista possui {elementos} elementos.')
maior_valor=max(valores)
print(f'O maior valor da lista é: {maior_valor}')
menor_valor=min(valores)
print(f'O menor valor da lista é: {menor_valor}')
soma_valores=sum(valores)
print(f'A soma de todos os valores da lista é: {soma_valores}')
print()
pesos=[58.5,63.2,71.3,69.4,68.2]
print(f'A lista de pesos é: {pesos}')
media_pesos=sum(pesos)/len(pesos)
print(f'A média dos pesos da lista é: {media_pesos}')
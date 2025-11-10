'''
Imutabilidade:
    Tentativas de alterar um elemento de uma tupla resultarão em um erro.
    Mas se um elemento da tupla for mutável, como uma lista, você pode modificar esse elemento.

'''
#1- Tentativas de alterar um elemento de uma tupla resultarão em um erro.
dimensoes_bagagem=(55,35,25)
# dimensoes_bagagem[0]=60 - Saída - TypeError: 'tuple' object does not support item assignment
#-------------------------------------------------------------------------------------------------------------------------------------------

#2-Se um elemento da tupla for mutável, como uma lista, você pode modificar esse elemento.
#A lista de itens pode ser atuallizada quando necessário. Mesmo que a tupla regras_bagagem seja imutável, o elemento itens_proibidos é uma lista, que é mutável
itens_proibidos=['liquidos acima de 100ml', 'objetos cortantes', 'material explosivo']
regras_bagagem=(dimensoes_bagagem, itens_proibidos)
print(regras_bagagem[1])
regras_bagagem[1].append('baterias de lítio')
print(regras_bagagem[1])


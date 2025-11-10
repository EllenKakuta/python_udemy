'''
Iteração em Listas
    Usando loop for
    Usando enumerate() para obter índice e valor ao iterar
'''
frutas=['maçã','banana','cereja','damasco','figo']
# Usando o loop for
for fruta in frutas:
    print(fruta)

# Usando enumerate() para obter índice e valor ao iterar:
for indice, fruta in enumerate(frutas):
    print(f'A fruta no índice {indice} é {fruta}')
#A função enumerate() retorna tanto o índice quanto o valor ao iterar sobre uma lista. Isso é útil quando você quer saber a posição (índice) de cada item na lista enquanto itera

'''
Em Python, a indexação começa em 0, então a primeira fruta 'maçã' está no índice 0
'''
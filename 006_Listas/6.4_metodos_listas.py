'''
Métodos de Listas
    sort(): ordena a lista in-place
    reverse(): inverte a ordem dos elementos in-place
    count(): conta o número de ocorrências de um elemento
    index(): retorna o índice da primeira ocorrência de um elemento




'''
#1- sort(): ordena a lista in-place
numeros=[23,1,45,6,12] 
frutas=['banana','maçã','banana','cereja','maçã','damasco']
print(numeros)
numeros.sort()
print(numeros)
print(frutas)
frutas.sort()
print(frutas)
numeros.sort(reverse=True)
print(numeros)
frutas.sort(reverse=True)
print(frutas)


#2- reverse(): inverte a ordem dos elementos in-place
numeros.reverse()
print(numeros)
frutas.reverse()
print(frutas)


#3- count(): conta o número de ocorrências de um elemento
ocorrencias_banana= frutas.count('banana')
print(ocorrencias_banana)
ocorrencias_numero_6= numeros.count(6)
print(ocorrencias_numero_6)


#4- index(): retorna o índice da primeira ocorrência de um elemento. Se o elemento não estiver presente, ele gerará um erro
indice_banana=frutas.index('banana')
print(indice_banana)
indice_23=numeros.index(23)
print(indice_23)
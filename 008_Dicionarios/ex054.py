#Dada a seguinte lista de números:
numeros=[1,2,3,4,5]
#a) Use a compreensão de dicionário para criar um novo dicionário onde as chaves são os números da lista e os valores são os quadrados desses números
dicionario={numero:numero**2 for numero in numeros}
print(dicionario)


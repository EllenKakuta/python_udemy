'''
FUNÇÃO LAMBDA COM MAP

Vamos a um exemplo que utilizaremos a função map() com uma função lambda para transformar uma lista de números, elevando cada número ao quadrado.

Problema:
Dada uma lista de números, retorne uma nova lista onde cada número é elevado ao quadrado.
'''

numero=[1,2,3,4,5]
numeros_ao_quadrado=list(map(lambda x: x**2,numero))
print(numeros_ao_quadrado)
'''
Explicação:
A função lambda lambda x: x**2 pega cada número x e retorna seu quadrado. A função map() aplica essa função lambda a cada item da lista numeros.
O resultado é um iterador com números elevados ao quadrado, então usamos list() para convertê-lo de volta em uma lista.
'''
#------------------------------------------------------------------------------------------------------------------------------------------

'''
Vamos criar um exemplo onde usaremos a função map() juntamente com uma função lambda para transformar uma lista de palavras em uma lista que contém o comprimento de cada palavra.

Problema:
Dada uma lista de palavras, retorne uma nova lista contendo o comprimento de cada palavra.
'''
palavras=['maça','banana','arroz','abacate']
comprimento=list(map(lambda x: len(x),palavras))
print(comprimento) #Saída [4, 6, 5, 7]
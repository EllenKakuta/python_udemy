'''
Listas Aninhadas (listas de listas)
    Criando e acessando listas dentro de listas
    Utilizando loops aninhados para iterar sobre elas

São basicamente listas que tem outras listas como seus elementos. Elas são úteis em muitas situações, especialmente ao representar estruturas bidimensionais como matrizes.
'''
#1-Criando listas aninhadas
matriz=[
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
#Aqui, a matriz é uma lista de 3 elementos, onde cada elemento é, por sua vez, uma lista de 3 números

#2- Acessando listas aninhadas:
#Para acessar um elemento específico, é necessário especificar dois índices, o índice da lista externa e o índice da lista interna
#Ex, para acessar o número 5
elemento=matriz[1][1]
print(elemento)
#O primeiro índice [1] refere-se à segunda lista [4,5,6], e o segundo índice [1], refere-se ao segundo elemento dessa lista que é 5 (linhas e colunas)


#3- Utilizando Loops aninhados para iterar
#Para iterar sobre cada elemento da matriz, usamos loops for aninhados
#Loop externo: itera sobre cada linha da matriz
#Loop interno: itera sobre cada número (ou elemento) dentro da linha atual
for linha in matriz:
    for coluna in linha:
        print(coluna,end=' ')
    print()


#4- Exemplo prático:
#Vamos supor que queremos calcular a transposta dessa matriz.
#A transposta de uma matriz é obtida trocando suas linhas por colunas
tranposta=[]
#Loop através de cada coluna da matriz original
for i in range(len(matriz[0])):
    #Inicializa uma linha temporária para construir uma linha da matriz transposta
    linha_temporaria=[]
    #Loop através de cada linha da matriz original
    for j in range(len(matriz)):
        #Adiciona o elemento da posição j,i(transposto) a linha temporária
        linha_temporaria.append(matriz[j][i])
    #Adiciona a linha temporária completa à matriz transposta
    tranposta.append(linha_temporaria)
print(tranposta)

for linha in tranposta:
    for coluna in linha:
        print(coluna, end=' ')
    print()

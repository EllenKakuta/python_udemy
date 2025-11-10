#aninhar um ou mais loops for dentro de outro for

#Inicia o loop externo, iterando a variável 'i' de 1 a 3 (o valor final 4 é exclusivo)
for i in range(1,4):
    #Inicia o loop interno, iterando a variável 'j' de 1 a 3 (o valor final 4 é exclusivo) para cada valor de 'i'
    for j in range(1,4):
        #Imprime o produto de 'i' e 'j', junto com os valores de 'i' e 'j' e os simbolos de multiplicação e igual
        print(f'{i} * {j} = {i*j}')
#Saída
# 1 * 1 = 1
# 1 * 2 = 2
# 1 * 3 = 3
# 2 * 1 = 2
# 2 * 2 = 4
# 2 * 3 = 6
# 3 * 1 = 3
# 3 * 2 = 6
# 3 * 3 = 9    
#-------------------------------------------------------------------------------------------------------------------------

#Exemplo que combina um for e um if em uma única linha para criar uma lista de quadrados dos números ímpares de 0 a 9

quadrados_impares=[x**2 for x in range(10) if x%2!=0]
print(quadrados_impares)

#Conversão em um loop for tradicional
quadrados_impares=[]
for x in range(10):
    if x%2!=0:
        quadrados_impares.append(x**2)
print(quadrados_impares)

#-------------------------------------------------------------------------------------------------------------------------
texto='Hello, world!'
consoantes=[char for char in texto if char.lower() not in 'aeiou']
print(consoantes)

#Conversão em loop for tradicional
consoantes=[]
for char in texto:
    if char.lower() not in 'aeiou':
        consoantes.append(char)
print(consoantes)
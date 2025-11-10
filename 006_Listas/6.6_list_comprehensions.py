'''
List Comprehensions
    Uma maneira concisa de criar listas: [x**2 for x in range(10) if x%2==0]

'List Comprehensions' são uma das características mais úteis e elegantes do Python
Elas oferecem uma maneira concisa de criar listas, e são frequentemente mais empreensíveis e mais eficientes do que usar loops
'''
##Exemplo List Comprehension
#1- Exemplo básico
quadrados=[x**2 for x in range(10)]
print(quadrados)

##Exemplo tradicional
quadrados=[]
for x in range(10):
    quadrados.append(x**2)
print( quadrados)
#----------------------------------------------------------------------------------------------------------------------------


#2- Tradicional
##Exemplo com condicional e tradicional
quadrados_pares=[]
for x in range(10):
    if x%2==0:
        quadrados_pares.append(x**2)
print(quadrados_pares)

##Exemplo com List Comprehension
quadrados=[x**2 for x in range(10) if x%2==0]
print(quadrados)
#----------------------------------------------------------------------------------------------------------------------------


a=[1,2,3,4]
b=[1,2,3,4]
##Exemplo tradicional
combinacoes=[]
for x in a:
    for y in b:
        if x+y==5:
            combinacoes.append((x,y))
print(combinacoes)
##Exemplo com List Comprehension
combinacoes=[(x,y)for x in a for y in b if x+y==5]
print(combinacoes)
'''
Comparando Tuplas:
    Tuplas podem ser comparadas usando operadores de comparação: (1,2) < (1,3)
'''
'''
Quando duas tuplas sçao comparadas, a comparação é realizada elemento por elemento, começando pelo primeiro. Assim que um par de elementos é encontrado onde um é menor (ou maior) que outro, a comparação retorna True ou False e não prossegue para os próximos elementos.
Se todos os elementos comparados forem iguais e uma das tuplas for mais curta que a outra, a tupla mais curta é considerada menor
'''
#1-Comparando o primeiro elemento
t1=(1,2)
t2=(1,3)
print(t1 < t2) #Isso imprimirá True, porque 2 (de t1) é menor que 3 (de t2)

#2- Ignorando elementos iguais
t1=(1,2,3)
t2=(1,2,4)
print(t1<t2)#Isso imprimirá True, pois, apesar de 1 e 2 serem iguais em ambas as tuplas, 3(de t1) é menor que 4(de t2)

#3- Comparando tuplas de diferentes tamanhos
t1=(1,2)
t2=(1,2,3)
print(t1<t2) #Isso imprimirá True, pois t1 é mais curto que t2, mesmo que todos os seus elementos correspondentes sejam iguais

#4- Comparação de elementos de diferentes tipos:
#Supondo que as tuplas tenham elementos de diferentes tipos, o Python irá compará-los com basee em suas ordens de classificação interna (por exemplo, int antes de str)
t1=(1,'maçã')
t2=(2,'banana')
print(t1<t2) #Isso imprimirá True, pois 1 é menor que 2. A comparação não chega a comparar 'maçã' com 'banana'

'''
Estes exemplos mostram como as tuplas são comparadas em Python. Esta forma de comparação é muito útil em diversas situações, como quando as tuplas são usadas como chaves em dicionários ou quando estão em uma lista e você quer ordená-las
'''
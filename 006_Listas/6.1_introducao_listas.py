'''
Introdução às Listas
    Definição e utilizade das listas em Python
        Listas são uma das estruturas de dados mais fundamentais em Python. Elas são coleções ordenadas de itens (que podem ser qualquer tipo) e são muitos versáteis.

        Vamos supor que você quer armazenas as notas de um aluno em diferentes matérias. Uma lista é perfeita pra isso
    
'''
#Definindo uma lista de notas de um aluno
nota_aluno=[85,90,78,92,88]
print(nota_aluno)
'''
A utilidade das listas em Python é vasta, elas podem ser usadas para armazenar conjuntos de dados relacionados, manipular esses dados e percorrê-los.

    Diferença entre listas e outros tipos de dados
        Para entender as diferenças, vamos comparar listas com alguns outros tipos de dados em Python
'''
#1. Listas vs. Inteiros/Floats: Inteiros e floats representam números, enquanto listas podem armazenar múltiplos itens, que podem ser números ou outros tipos de dados
numero=5
print(type(numero)) #Saída <class 'int'>

lista_de_numeros=[5,10,15]
print(type(lista_de_numeros)) #Saída <class 'list'>


#Listas vs. Strings: Strings são sequências de caracteres. Listas, por outro lado, podem armazenar caracteres, números e até outras listas
mensagem='Olá'
print(type(mensagem)) #Saída <class 'str'>

lista_de_strings=['Olá', 'mundo']
print(type(lista_de_strings)) #Saída <class 'list'>

#Listas vs. Tuplas: Ambas podem armazenar múltiplos itens, mas as listas são mutáveis (o conteúdo pode ser alterado), enquanto as tuplas são imutáveis.
lista=[1,2,3]
lista[0]=100 #Isso é valido
lista[1]=50
print(lista) #Saída [100, 50, 3]

tupla=(1,2,3)
#tupla[0]=100 #Isso geraria um erro porque tuplas são imutáveis
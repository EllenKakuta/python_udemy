'''
Operações Básicas com Listas
 1-   Adicionar elementos: append(), insert()
 2-  Remover elementos: remove(), pop()
 3-   Concatenar listas: +, extend()
 4-   Repetir listas: *
 5-   Verificar se um item está na lista: in
----------------------------------------------------------------------------------------------------------------------------



1-Adicionar elementos
- append()- adiciona ao FINAL da lista
- insert()- insere item em uma posição específica - Informando através do índice
    frutas=['maçã', 'banana','cereja']
    frutas.insert(1,'abacate'
    print(frutas)
    saída-> ['maçã','abacate','banana','cereja']


2- Remover elementos
- remove()- remove o PRIMEIRO item da lista QUE TEM O VALOR ESPECIFICADO
     frutas=['maçã', 'banana','cereja']
     frutas.remove('banana')
     print(frutas)
     saída-> ['maçã,'cereja']
- pop()- remove através do ÍNDICE (ou o último item, se o índice não for especificado)


3- Concatenar listas
- '+' - Une duas listas
    lista1=[1,2,3]
    lista2=[4,5,6]
    união= lista1+lista2
    print(união)
    saída-> [1,2,3,4,5,6]
-extend() - Adiciona os elementos de uma lista (ou qualquer iterável) ao final da lista atual
    lista1=[1,2,3]
    lista2=[4,5,6]
    lista1.extend(lista2)
    print(lista1)
    saída-> [1,2,3,4,5,6]


4- Repetir listas
- '*' - Repete a lista um número específico de vezes
repeticao=['a','b']
print(repeticao)
saida -> ['a','b']

repeticao=['a','b'] * 3
print(repeticao)
saida -> ['a','b','a','b','a','b']


5- Verificar se um item está na lista
- in - Retorna True se um elemento está presente na lista, caso contrário retorna False
    frutas=['maçã', 'banana','cereja']
    print('banana' in frutas)
    saída-> True
    print('uva' in frutas)
    saída-> False
'''


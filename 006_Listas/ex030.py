'''
Exercício: Operações Básicas com Listas
Objetivo: Familiarizar-se com operações fundamentais em listas, como adicionar, remover elementos, concatenar listas, repetir e verificar a presença de um item

Instruções:
1- Comece com uma lista vazia chamada animais
2- Adicione os seguintes animais a lista usando o método append(): 'gato','cachorro','pássaro'
3- Insira 'peixe' na segunda posição da lista usando o método insert()
4- Remova 'gato' da lista usando o método remove()
5- Remova o último animal da lista usando o método pop() e armazene-o em uma variável chamada animal_removido
6- Crie uma segunda lista chamada novos_animais com os valores 'tartaruga' e 'hamster'
7- Concatene as duas listas (animais e novos_animais) usando o operador + e armazene o resultado na lista todos_animais
8- Duplique os elementos da lista todos_animais usando operador * e armazene o resultado em animais_duplicados
9- Verifique se 'cachorro' está na lista todos_animais usando o operador in e imprima o resultado
'''
animais=[]
animais.append('gato')
animais.append('cachorro')
animais.append('pássaro')
print(animais)
animais.insert(1,'peixe')
print(animais)
animais.remove('gato')
print(animais)
animal_removido=animais.pop()
print(animais)
novos_animais=['tartaruga','hamster']
todos_animais=animais+novos_animais
animais_duplicados=todos_animais *2
print('cachorro' in todos_animais)
print(todos_animais)
print(animais_duplicados)

#1- Sintaxe básica
animal={'tipo': 'gato', 'cor':'branco', 'idade':3}
print(animal)

#2- Dicionário vazio
estudante={}
estudante['nome']='Carlos'
estudante['curso']='Matemática'
estudante['semestre']=2
print(estudante)

#3-Dicionários com múltiplos itens
livro={'titulo':'A Arte da Guerra', 'autor':'Sun Tzu', 'publicado': -500}
print(livro)

#4 - Dicionarios aninhados
universidade={'nome':'Universidade Federal', 'localidade':{'cidade':'Rio de Janeiro', 'bairro':'centro'}}
print(universidade['nome'],universidade['localidade']['cidade'])
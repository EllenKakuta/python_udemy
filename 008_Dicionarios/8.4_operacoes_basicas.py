'''
Operações básicas com Dicionários
    Adicionando itens
    Atualizando itens
    Removendo itens (del, pop(), popitem())
    Copiando dicionários (copy(), dict())
'''
produto={
    'id':12345,
    'nome':'Camisa Polo',
    'cor':'Vermelho',
    'preco':49.90,
    'estoque':100
}
print(produto)
#1-Adicionando itens
produto['marca']='FashionBrand'
produto['desconto']=10
print(f'\nApós adicionar itens: {produto}')
#-------------------------------------------------------------------------------------------------------------------------------------------

#2- Atualizando itens
produto['preco']=59.90
produto['desconto']=15
print(f'\nApós atualizar itens:{produto}')
#-------------------------------------------------------------------------------------------------------------------------------------------

#3- Removendo itens (del, pop(), popitem())
del produto['desconto'] #remove o item do dicionário
cor_removida=produto.pop('cor') #remove item por chave
print(f'\nCor removida: {cor_removida}')
print(f'\nApós deletar itens: {produto}')
item_removido=produto.popitem()#Remove o último
print(f'\nItem removido: {item_removido}')
print(f'\nApós remover itens: {produto}')
#-------------------------------------------------------------------------------------------------------------------------------------------

#4-  Copiando dicionários (copy(), dict())
produto_copia_1=produto.copy()
produto_copia_2=dict(produto)
print(f'Cópias do produto \nCópia 1: {produto_copia_1} \nCópia 2: {produto_copia_2}')

'''
O método copy() é uma função integrada em objetos de dicionário em Python. Ele cria uma cópia superficial (shallow copy) do dicionário. 
Isso significa que os valores dos itens (pares chave-valor) são copiados, mas se esses valores forem objetos mutáveis (como listas ou outros dicionários), eles ainda serão compartilhados entre o dicionário original e a cópia

A função dict() pode ser usada para criar uma cópia rasa (shallow copy) ou profunda (deep copy) do dicionário, dependendo de como ela é usada. Ao passar outro dicionário como argumento para dict(), você cria uma cópia rasa. No entanto, se quiser criar uma cópia profunda, precisará usar a bibilioteca copy e o método deepcopy().
'''
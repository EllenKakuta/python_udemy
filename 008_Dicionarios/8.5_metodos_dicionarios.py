'''
Métodos de dicionários
    keys(), values(), e items()
    clear()
    setdefault()
    update()
    fromkeys()
'''
livro={
    'titulo':'O Pequeno Príncipe',
    'autor':'Antoine de Saint-Exupéry',
    'ano':1943,
    'editora':'Reynal & Hitchcock',
    'preco':20.5
}

#1- keys(), values(), e items()
print(f'Chaves do dicionários: {list(livro.keys())}')
print(f'Valores do dicionário: {list(livro.values())}')
print(f'Itens do dicionário: {list(livro.items())}') #retorna pares chave-valor
#-------------------------------------------------------------------------------------------------------------------------------------------

#2- Clear()
copia_livro=livro.copy()
copia_livro.clear()#remove todos os itens do dicionario
print(f'Dicionário após o clear(): {copia_livro}')
#-------------------------------------------------------------------------------------------------------------------------------------------

#3- setdefault()
# Retorna o valor da chave especificada. Se a chave não existir, insere a chave com um valor especificado (ou padrõo se nenhum valor for fornecido)
isbn=livro.setdefault('isbn', "978-3-16-148410-0")
print(f'ISBN: {isbn}')
print(f'Dicionário após o setdefault(): {livro}')
#-------------------------------------------------------------------------------------------------------------------------------------------

#4- update()
atualizacoes={
    'preco':18.5,
    'formato':'Capa dura'
}

livro.update(atualizacoes)
print(f'Dicionario após update(): {livro}')
#-------------------------------------------------------------------------------------------------------------------------------------------

#5- fromkeys()
#Retorna um novo dicionário com chaves de um iterável e valor definido
#Lista de chaves que queremos usar para criar um novo dicionário
chaves=['Titulo','Autor','Sinopse']
#Utilização do método .fromkeys() da classe dict para criar um novo dicionário. Todas as chaves especificadas na lista 'chaves' terão o valor 'Desconhecido'
novo_livro=dict.fromkeys(chaves, 'Desconhecido')
print(f'{novo_livro}')
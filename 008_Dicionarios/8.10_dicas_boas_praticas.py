'''
Dicas e Boas Práticas
    Quando e por que usar dicionários
    Cuidados com tipos de chaves mutáveis
    Dicionários vs Listas: quando usar cada um
'''
'''
1- Quando e por que usar dicionarios:
São ideais quando se tem um conjunto de chaves únicas e quer associar valores a elas. Por exemplo: imagine que você esteja criando um sistema para uma biblioteca e queira armazenar informações sobre livros com base no seu ISBN (uma chave única para cada livro)
'''
livros={
    '978-1234567890':{
        'titulo':'A Arte da Guerra',
        'autor':'Sun Tzu',
        'ano_publicacao':500
    },
    '978-0987654321':{
        'titulo':'1984',
        'autor':'George Orwell',
        'ano_publicacao':1949
    }
}

'''
2-Cuidados com tipos de chaves mutáveis
Evite usar tipos mutáveis, como listas, como chaves de dicionário. 
Eles podem causar comportamento inesperado e erros, pois, se a lista for alterada depois de ser usada como chaves, ela poderá interferir no mapeamento do dicionário
'''
#Ruim
ruim={}
lista_chave=[1,2,3]
# ruim[lista_chave]='valor' #Isso vai lançar um TypeError


#Bom 
bom={}
tupla_chave=(1,2,3)
bom[tupla_chave]='valor'
print(bom) #Saída {(1, 2, 3): 'valor'}

'''
3-Dicionários vs Listas: quando usar cada um
- Use listas quando a ordem dos itens por importante e quando você precisar de uma coleção ordenada de itens. Listas são ótimas para sequências onde os itens são frequentemente recuperados por sua posição na coleção
- Use dicionários quando você precisar associar valores a chaves únicas e desejar recuperação eficiente por chave. Dicionários são ideais para armazenar e recuperar dados de forma não sequencial

    A escolha entre dicionários e listas deve ser baseada na natureza dos dados e nas operações que você deseja realizar com eles. Se a ordem for importante ou se você estiver trabalhando com uma sequência, use uma lista. Se precisar de mapeamento de chave-valor rápidos, use um dicionário
'''
filmes_favoritos=['Pulp Fiction', 'Cidade de Deus', 'O Poderoso Chefão']
primeiro_filme=filmes_favoritos[0]
print(primeiro_filme)

contatos={
    'Alice':'555-1234',
    'Bob':'555-5678'
}

telefone_alice=contatos['Alice']
print(telefone_alice)


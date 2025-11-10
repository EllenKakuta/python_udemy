'''
Exercício: Gerenciando Inventário de Produtos

Contexto: Você trabalha em um depósito e possui um inventário de produtos armazenados em tuplas. Cada tupla contém o nome do produto, a quantidade em estoque e o preço unitário. Sua tarefa é acessar e exibir certas informações desses produtos.

Objetivo: Acesse e exiba informações específicas dos produtos usando índices e fatiamento de tuplas.

Instruções:
    - Comece definindo uma tupla chamada produto com as seguintes informações: 'Laptop', 10 (quantidade em estoque), 1500.00 (preço em dólares)

    - Exiba o nome do produto, em seguida, exiba a quantidade em estoque.

    - Mostre as informações excluindo o preço (ou seja, nome e quantidade em estoque) usando fatiamento de tuplas
'''
produto=('Laptop', 10, 1500.00)
print(f'Produto: {produto[0]} - Quantidade em estoque: {produto[1]} unidades')
print(f'Informações disponíveis do produto: {produto[:2]}')
'''
Exercício: Gerenciando Vendas de Produtos
Contexto: Você é gerente de vendas em uma loja de eletrônicos. Cada produto vendido é reistrado em uma tupla que contém o nome do produto, seu preço fixo e uma lista das vendas realizadas durante o mês (quantidade vendidas a cada dia)
Objetivo: Entenda a imutabilidade das tuplas enquanto gerencia o registro de vendas diárias de um produto específico.
Instruções:
    Registro de produto:
        Crie uma tupla chamada produto com as seguintes informações: 'Smartphone', 1000.00 (preço em dólares), [2,3,4] (vendas nos três primeiros dias do mês)
    Tentativa de Alteração de Imutabilidade:
        Tentar alterar o preço do 'Smartphone' para 1100.00. Observe o erro gerado e explique porque ele ocorre.
    Atualização de vendas:
        Um novo lote de 'Smartphone' foi vendido e você vendeu mais 5 unidades no quarto dia. Adicione esse número a lista de vendas
        Exiba a lista de vendas atualizada para 'Smartphone'
'''
# vendas_diarias=[2,3,4]
produto=('Smartphone', 1000.00, [2,3,4])
print(produto)
#produto[1]=1100.00 #TypeError: 'tuple' object does not support item assignment
produto[2].append(5)
print(produto)

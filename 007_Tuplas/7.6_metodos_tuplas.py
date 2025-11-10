'''
Métodos de Tuplas:
    count(): conta o número de vezes que um elemento aparece na tupla.
    index(): retorna o índice do primeiro elemento que corresponde ao valor esperado.
'''
#Count():
# Tupla que representa as vendas de produtos durante a semana, onde cada número é um código de produto.
# Para saber quantas vezes o produto foi vendido durante a semana, pode-se usar o método count()
vendas=(101,102,103,101,102,101,104)
vendas_produto_101=vendas.count(101)
print(f'O produto 101 foi vendido {vendas_produto_101} vezes.')
#------------------------------------------------------------------------------------------------------------------------------------

#Index()
#Verificar quando o produto foi vendido pela primeira vez durante a semana.
vendas=(101,102,103,101,102,101,104,103)
primeiro_dia_venda_103=vendas.index(103)+1
print(f'O produto 103 foi vendido pela primeira vez no {primeiro_dia_venda_103}º dia da semana.')


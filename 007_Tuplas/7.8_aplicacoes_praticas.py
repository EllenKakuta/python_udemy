'''
Aplicações Práticas:
    Retornando múltiplos valores de uma função usando tuplas;
    Uso de tuplas em loops for: for a, b in [(1,2),(3,4)]
    Trocando valores entre duas variáveis: a,b = b,a


Exemplo prático: Analisando vendas
Contexto: Você é um analista em uma loja e precisa acompanhar as vendas diárias de dois produtos: A e B. Seu objetido é calcular o total vendido e o produto mais vendido no dia.   
'''
#1-Retornando múltiplos valores de uma função usando tuplas
#Criar função que retorna o total vendido e o produto mais vendido do dia
def analisar_vendas(vendas_a, vendas_b):
    total_vendido=vendas_a+vendas_b
    mais_vendido= 'A' if vendas_a > vendas_b else 'B'
    return total_vendido, mais_vendido

total, top_produto = analisar_vendas(100,85)
print(f'Total vendido: {total}')
print(f'Produto mais vendido: {top_produto}')
#------------------------------------------------------------------------------------------------------------------------------------

#2-Uso de tuplas em loops for
#Há uma lista de vendas de ambos os produtos em pares para alguns dias, e você quer imprimir as vendas de cada dia
vendas=[(100,90),(110,115),(105,100)]
for vendas_a, vendas_b in vendas:
    print(f'Vendas de A: {vendas_a}, Vendas de B: {vendas_b}')
#------------------------------------------------------------------------------------------------------------------------------------

#3- Trocando valores entre duas variáveis
# No final do dia, você percebeu que confundiu as vendas dos produtos A e B e precisa trocar os valores para corrigir.
vendas_a=100
vendas_b=85
vendas_a, vendas_b = vendas_b, vendas_a
print(f'Vendas corrigidas - A: {vendas_a}, B: {vendas_b}')
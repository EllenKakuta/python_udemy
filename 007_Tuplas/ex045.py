'''
Exercício: Gerenciamento de Estoque
Contexto: Você trabalha no controle de estoque de uma empresa de eletrônicos. A empresa vende 2 produtos populares: smartphones e smartwatches
Diariamente, você precisa calculas o total de produtos vendidos, identificar qual produto foi mais vendido e reorganizar os números caso haja algum erro nas entradas.
Instruções:
1- Retornando múltiplos valores de uma função usando tuplas
    - Crie uma função chamada resumo_vendas que aceite dois argumentos: vendas_smartphones e vendas_smartwatches
    - A função deve retornar o total de vendas e o nome do produto mais vendido (seja 'smartphone' ou smartwatch')
    - Exemplo de entrada: 80 smartphones vendidos e 70 smartwatches vendidos.
    Pergunta: Qual é o total de vendas e qual produto foi mais vendido?
2- Uso de tuplas em loops for
    - Dada a lista vendas_semana=[(70,65),(80,82),(90,88)], onde cada tupla representa as vendas de smartphones e smartwatches em um dia, respectivamente
    - Use um loop for para imprimir as vendas de smartphones e smartwatches para cada dia.
    Pergunta: Quais foram as vendas de smartphones e smartwatches para cada dia?
3-Trocando valores entre duas variáveis
    - Suponha que você cometeu um ero e registrou as vendas de segunda-feira de forma invertida: vendas_segunda=(65,70), onde o primeiro valor é para smartwatches e o segundo para smartphones
    - Corrija essa entrada invertendo os valores.
    Pegunta: Qual é a entrada corrigida ára as vendas de segunda-feira?
'''
def resumo_vendas(vendas_smartphones, vendas_smartwatches):
    total_vendas= vendas_smartphones+vendas_smartwatches
    mais_vendido= 'smartphone' if vendas_smartphones > vendas_smartwatches else 'smartwatch'
    return total_vendas, mais_vendido

total_vendas, mais_vendido=resumo_vendas(80,70)
print(f'O total das vendas foi de {total_vendas} produtos, e o produto mais vendido foi {mais_vendido}')

vendas_semana=[(70,65),(80,82),(90,88)]
for smartphone, smartwatch in vendas_semana:
    print(f'Venda diária de smartphone: {smartphone} - Venda diária de smartwatch: {smartwatch}')



vendas_segunda=(65,70)
vendas_segunda= vendas_segunda[::-1]
#Utiliza o fatiamento (slicing), Especificamente, o [::-1] é um atalho para inverter a ordem dos elementos dentro de uma sequÊncia (pode ser lista, string, tupla, etc)
print(f'Vendas corrigidas de segunda-feira: smartphone: {vendas_segunda[0]} - smartwatch: {vendas_segunda[1]}')
'''
Instruções:
1- Use uma list comprehension para criar uma lista dos dez primeiros números elevados ao cubo e imprima o resultado
2- Use uma list comprehension para criar uma lista contendo todos os números de 1 a 20 que são divisíveis por 3. Imprima o resultado
3- Dada uma lista de palavras frutas=['maçã','banana','manga','uva','abacaxi','laranja'], use uma list comprehension para criar uma lista com frutas que possuem mais de 5 caracteres
4- Dada a lista notas=[89,92,56,78,45,34,90,99,65,76,80,82], use uma list comprehension para obter todas as notas acima de 75 e imprima o resultado
'''

numeros_ao_cubo=[x**3 for x in range(0,10)]
print(f'Os 10 primeiros números de uma lista elevados ao cubo são: {numeros_ao_cubo}')
numeros_divisiveis_3=[x for x in range(1,21) if x%3==0]
print(f'Entre 1 a 20 os números divisíveis por 3 são: {numeros_divisiveis_3}')
frutas=['maçã','banana','manga','uva','abacaxi','laranja']
mais_de_cinco=[fruta for fruta in frutas if len(fruta)>5]
print(f'Frutas na lista com mais de 5 letras: {mais_de_cinco}')
notas=[89,92,56,78,45,34,90,99,65,76,80,82]
acima_de_75=[nota for nota in notas if nota>75]
print(f'Notas acima de 75: {acima_de_75}')
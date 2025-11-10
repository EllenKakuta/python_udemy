#EXERCÍCIO: FUNÇÃO PARA CALCULAR ESTATÍSTICAS DE NÚMEROS

def estatisticas(*args):
    return sum(args)/len(args), max(args), min(args)

numeros = list(map(float,input('Digite uma sequência de números separados por espaços: ').split()))
media, maior, menor = estatisticas(*numeros)
print(f'Média: {media}\nMaior número: {maior}\nMenor número: {menor}')

'''
.split(): O método split() é chamado na string de entrada fornecida pelo usuário. Ele divide a string em partes separadas por espaços em branco, criando uma lista de strings

map(float,...): A função map() é usada para aplicar a função float() a cada elemento da lista de strings. A função float() é responsável por converter uma string que representa um número em um número de ponto flutuante. Isso é feito para garantir que todos os números da sequência digitada sejam tratados como valores numéricos de ponto flutuante.

list(...): O resultado da função map(float,...) é convertido em uma lista de números de ponto flutuante. Agora, a variável números é uma lista contendo os números digitados pelo usuário, convertidos em valores de ponto flutuante.

Depois disso, a função estatisticas(*numeros) é chamada com a lista de números desempacotada usando o operador *. A função estatistica calcula a média, o maior e o menor número da sequência e retorna esses valores.

Finalmente os valores são impressos na tela usando a função print() para mostrar a média, o maior e o menor número da sequência digitada pelo usuário.
'''
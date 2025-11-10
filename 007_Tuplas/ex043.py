'''
Exercício: Análise de Avaliações de Filmes
Contexto: Você é um analista em uma plataforma de streaming e recebeu uma lista de avaliações de um filme recém-lançado. As avaliações são dadas como estrelas, variando de 1 a 5. Você deve analisar essas avaliações para fornecer insights sobre a recepção do filme.
Dados fornecidos: avaliacoes=(5,4,4,3,5,2,4,3,5,5,1,4,3,5,2)
Objetivo: Use os métodos de tupla para responder as perguntas:
    Quantas vezes o filme foi avaliado com 5 estrelas?
    Em que posição da sequência aparece a primeira avaliação de 1 estrela
Instruções:
    Utilize o método count() para determinar o número de avaliações de 5 estrelas na tupla avaliacoes.
    Utilize o método index() para encontrar a posição da primeira avaliação de 1 estrela na tupla avaliacoes
'''
avaliacoes=(5,4,4,3,5,2,4,3,5,5,1,4,3,5,2)
quantidade_cinco_estrelas= avaliacoes.count(5)
print(f'Quantas vezes o filme foi avaliado com 5 estrelas? {quantidade_cinco_estrelas}')
sequencia_uma_estrela = avaliacoes.index(1)+1
print(f'Em que posição da sequência aparece a primeira avaliação de 1 estrela? {sequencia_uma_estrela}°')
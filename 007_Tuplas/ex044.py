'''
Exercício: Gestão de Pacotes de Viagem
Contexto: Você trabalha em uma agência de turismo e tem pacotes de viagem que são representados como tuplas. Cada pacote contém o destino, o número de noites e o preço. Para facilitar o processamento desses pacotes, você precisa desempacotar os detalhes em variáveis individuais
Dados fornecidos: pacote_viagem=('Paris', 5, 1500)
Objetivo: Desempacote os detalhes do pacote de viagem em variáveis individuais e imprima as informações.
Intruções: 
    Atribua os valores das tupla pacote_viagem a 3 variáveis: destino, noites e preco
    Imprima o destino, o número de noites e o preço do pacote
'''
pacote_viagem=('Paris', 5, 1500)
destino, noites, preco = pacote_viagem
print(f'Destino da viagem: {destino}\nQuantidade de noites: {noites}\nValor do pacote: ${preco}')
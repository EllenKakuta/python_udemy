'''
Slicing de Listas - O slicing (fatiamento) é uma maneira poderosa de acessar subconjuntos de listas
    Como acessar subconjuntos de listas: minha_lista[1:3]
    Omissão de índices iniciais ou finais: minha lista[:2], minha_lista[2:]
    Slicing com passos: minha_lista[::2]


No slicing, o formato geral é lista[início:fim:passo] 
    Início: é onde o slicing começa. Se especificado, iniciará a partir deste índice.
    Fim: é onde o slicing termina, mas é exclusivo, o que significa que o índice de término especificado não será incluso no slice
    Passo: é o intervalo entre os índices. Isso define de quantos em quantos índices a lista será 'fatiada'

'''

minha_lista=[0,1,2,3,4,5,6,7,8,9]
#1- Como acessar subconjuntos de listas
subconjuntos= minha_lista[1:4] #Começa no índice 1 a termina no 4, nesse caso o 4 índice não é incluso
print(subconjuntos) #Saída [1, 2, 3]

#2- Omissão de índices iniciais ou finais
#Se omitirmos o índice inicial, o Python começara o fatiamento desde o ínicio da lista, Se omitirmos o índice final, ele continuará até o final da lista. 
# Pega todos os elementos até o índice 2 (exclusivo)
primeiros_elementos= minha_lista[:2] # inicia na posição 0 e finaliza na posição 2
print(primeiros_elementos) #Saída [0, 1]
elementos_depois_do_indice_2=minha_lista[2:] #Começa do índice 2 e vai até o útimo índice
print(elementos_depois_do_indice_2) #Saída [2, 3, 4, 5, 6, 7, 8, 9]


#3- Slicing com passos: minha_lista[::2]
#Podemos também especificar um passo (ou incremento) para o fatiamento. 
#Pega todos os elementos com uma passo de 2 (pegando alternadamente)
elementos_alternados=minha_lista[::2] 
print(elementos_alternados) #Saída [0, 2, 4, 6, 8]

subconjunto_alternado = minha_lista[2:8:2]
print(subconjunto_alternado) #Saída [2, 4, 6]
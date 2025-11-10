#EXERCÍCIO - ESTRELAS DESCENDENTES

for i in range(5,0,-1):
    print('*'*i)

#EXERCÍCIO - PALAVRA COM MAIS DE 4 LETRAS

palavras=['casa','carro','sol','árvore']
for palavra in palavras:
    if len(palavra)>4:
        print(palavra)
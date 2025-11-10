'''
Compreensão de dicionários (Dictionary Comprehension)
    Sintaxe básica
    Exemplos práticos
'''
#Sintaxe básica:
#{chave: valor for item in iterável}

quadrado={x:x**2 for x in range(1,6)}
print(quadrado)

#Usando loop for tradicional
quadrado={}
for x in range(1,6):
    quadrado[x]=x**2
print(quadrado)

#Converter chaves em valores e valores em chaves:
original={'a':1,'b':2,'c':3}
invertido={valor: chave for chave, valor in original.items()}
print(invertido)

invertido={}
for chave, valor in original.items():
    invertido[valor]=chave
print(invertido)


#Filtrando itens de um dicionário
precos={
    'laptop':1000,
    'mouse':25,
    'monitor':200,
    'teclado':30,
    'cabo hdmi':10
}

caros={}
for produto, preco in precos.items():
    if preco > 50:
        caros[produto]=preco
print(caros)


caros={produto:preco for produto, preco in precos.items() if preco > 50}
print(caros)



#Dicionario com palavras e seus comprimentos
palavras={'Python','Compreensão','Dicionário'}
comprimentos={palavra: len(palavra) for palavra in palavras}
print(comprimentos)

comprimentos={}
for palavra in palavras:
    comprimentos[palavra]=len(palavra)
print(comprimentos)
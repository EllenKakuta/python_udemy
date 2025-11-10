'''
Instruções:
- Dada a string palavra='Python', converta-a para uma lista de caracteres e imprima a lista resultante. Use o método list() para isso
- Dada a frase frase='Aprender Python é divertido!', divida-a em uma lista de palavras e imprima a lista resultante. Utilize o método split()
- Usando a lista do Passo 2, junte as palavras para formar a frase original novamente e imprima-a. Utilize o método join()
- Dada a lista itens=['maçã','banana','cereja'], converta-a em uma string onde cada item é separado por uma vírgula e um espaço e imprima a string resultante.
Ex: 'maçã, banana, cereja'.
'''
palavra='Python'
lista_caracteres=list(palavra)
print(f'Lista de caracteres: {lista_caracteres}')

frase='Aprender Python é divertido!'
lista_palavras=frase.split()
print(f'Lista de palavras: {lista_palavras}')

frase_reconstruida=' '.join(lista_palavras)
print(f'Frase reconstruída: {frase_reconstruida}')

itens=['maçã','banana','cereja']
string_itens= ', '.join(itens)
print(f'String de itens: {string_itens}')
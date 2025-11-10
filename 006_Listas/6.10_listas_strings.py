'''
Listas e Strings
    Conversão de strings para listas: list(), split()
    Conversão de listas para strings: join()

'''
#Conversão de strings para listas
#A- Usando list()
string='olá'
lista_s=list(string)
print(lista_s)
print()
#Ao usar a função list() em uma string, cada caractere da string será um elemento da lista resultante

#B- Usando split()
frase='Python é divertido'
palavras=frase.split()
print(palavras)
#A função split() é usada para dividir uma string em uma lista com base em um delimitador especificado. Se nenhum delimitador for especificado, ela dividirá a string nos espaços em branco.

data='26/08/2025'
elementos_data=data.split('/')
print(elementos_data)
print()


#C- Usando join()
lista_palavras=['Python', 'é', 'incrível']
uniao_frase=' '.join(lista_palavras)
print(uniao_frase)
#A função join() é usada para converter uma lista em uma string. Ela une os elementos de uma lista em uma única string com base em um delimitador específico.
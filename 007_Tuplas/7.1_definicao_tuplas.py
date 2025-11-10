'''
Tuplas:
    São similares as listas, mas são imutáveis, o que significa que uma vez definidas, os elementos não podem ser modificados.


Exemplo prático: Informações de um livro

    Suponha que você esteja criando um sistema para bibilioteca. Uma das tarefas é representar informações sobre um livro. Você pode escolher tuplas para representar essas informações porque, uma vez que um livro é adicionado ao sistema, certas informações sobre ele, como o título, autor e ISBN, geramente não mudam

    Portanto, para um livro com o título 'A Arte da Guerra", autor 'Sun Tzu' e ISBN '978-8572835080', pode-se representar essas informações como uma tupla    
'''
livro=('A Arte da Guerra','Sun Tzu', '978-8572835000')
#Acessar informações
titulo=livro[0]
autor=livro[1]
isbn=livro[2]
print(titulo) #saída: A Arte da Guerra
print(autor) #saída: Sun Tzu
print(isbn) #saída: 978-8572835000


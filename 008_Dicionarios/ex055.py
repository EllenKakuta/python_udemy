def registrar_livro(titulo,autor,ano):
    return{
        'titulo':titulo,
        'autor':autor,
        'ano':ano
    }
livro = registrar_livro('1984','George Orwell',1949)
print(livro)

def exibir_livro(livro):
    for k,v in livro.items():
        print(f'{k.title()}: {v}')

exibir_livro(livro)
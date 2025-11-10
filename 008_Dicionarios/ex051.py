filme={
    'titulo':'Inception',
    'diretor':'Christopher Nolan',
    'ano':2010,
    'genero':'Ficção Científica'
}

print(f'Chaves: {list(filme.keys())}')
print(f'Valores: {list(filme.values())}')
print(f'Itens: {list(filme.items())}')
print()
copia_dicionario=filme.copy()
print(f'Antes do clear(): {copia_dicionario}')
copia_dicionario.clear()
print(f'Após o clear(): {copia_dicionario}')
print()
elenco=filme.setdefault('elenco',['Leonardo diCaprio', 'Ellen Page'])
print(f'Dicionário após setdefault(): {filme}')
print()
atualiza={
    'duracao': '148 min',
    'idioma': 'Inglês'
}
filme.update(atualiza)
print(f'Após update: {filme}')
print()
chaves=['nome', 'idade','ocupacao']
perfil= dict.fromkeys(chaves,'Desconhecido')
print(f'Novo dicionário: {perfil}')

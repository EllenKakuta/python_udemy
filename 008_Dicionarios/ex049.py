artista={
    'nome':'Ludwig van Beethoven',
    'nascimento': 1770,
    'falecimento':1827,
    'nacionalidade':'Alemã',
    'estilo':'Clássico'
}

print(f'Nome do artista: {artista['nome']}')
#print(artista['profissao'])


print(f'Nacionalidade: {artista.get('nacionalidade')}')
print(f'Profissão: {artista.get('profissao', 'Informação indisponível')}')

if 'estilo' in artista:
    print(f'Estilo musical: {artista['estilo']}')
else:
    print(f'Estilo musical não especificado')

if 'instrumento musical' in artista:
    print(f'Instrumento: {artista['instrumento musical']}')
else:
    print(f'Instrumento musical não especificado')
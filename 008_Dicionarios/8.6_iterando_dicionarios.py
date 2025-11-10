'''
Iterando sobre dicionários
    Usando loops for
    Iterando sobre chaves, valores e itens
'''

notas={
    'matematica': 8.5,
    'portugues': 9.0,
    'historia': 7.5,
    'geografia': 8.0,
    'quimica': 9.5
}

# Usando loop 'for' - Por padrão, a iteração é feita sobre as chaves
print(f'Matérias cursadas pelo aluno: ')
for materia in notas:
    print(materia)

print()

print(f'Matérias usando keys(): ')
for materia in notas.keys():
    print(materia)

print()

#Iterando apenas sobre os valores (notas)
print(f'Notas do aluno: ')
total = 0
for nota in notas.values():
    print(nota)
    total +=nota
media=total/len(notas)
print(f'Média das notas: {media}')
print()
#Iterando sobre chaves e valores simultaneamente (itens)
print(f'Relatório de notas: ')
for materia, nota in notas.items():
    print(f'{materia}: {nota}')
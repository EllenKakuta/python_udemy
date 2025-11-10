'''
Instruções:
- Dada a lista de nomes=['Alice','Bruno','Clara','Daniel','Eduarda'], use loop for para imprimir cada nome da lista
- Utilizando a mesma lista de nomes, imprima o nome juntamente com a sua posição na lista (índice). Para isso, utilize a função enumerate()
- Dada a lista notas=[85,90,78,92,88], use a função enumerate() para imprimir o nome do aluno na lista nomes e sua respectiva nota da lista notas.
Este exercício permite prativar a iteração em listas e combinar informações de múltiplas listas usando índices, tudo isso enquanto se familiarizam com a função útil enumerate()
'''
nomes=['Alice','Bruno','Clara','Daniel','Eduarda']
for nome in nomes:
    print(nome)
print()
for indice, nome in enumerate(nomes):
    print(f'Índice: {indice+1} - {nome}')
print()
notas=[85,90,78,92,88]
for indice,nome in enumerate(nomes):
    print(f'Nome: {nome} - Nota: {notas[indice]}')


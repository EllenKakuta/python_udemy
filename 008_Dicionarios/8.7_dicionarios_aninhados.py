'''
Dicionários Aninhados
    Acessando e modificando valores em dicionários aninhados
'''
# Dicionário dentro de outro dicionário. Forma útil de representar, por exemplo, dados hierárquicos ou estruturados

alunos={
    'Joao':{
        'matematica':8.5,
        'portugues':9.0,
        'historia':7.5
    },
     'Maria':{
        'matematica':9.5,
        'portugues':8.0,
        'historia':8.7
    },
     'Pedro':{
        'matematica':7.0,
        'portugues': 7.5,
        'historia':8.0,
        'geografia':9.0
    },
}

#Acessando notas do João em Matemática

nota_joao_matematica=alunos['Joao']['matematica']
print(f'Nota do João em Matemática: {nota_joao_matematica}')
print()

#Modificando a nota de Maria em Geografira
alunos['Maria']['geografia']=9.2
print(f'Nota atualizada de Maria em Geografia: {alunos["Maria"]["geografia"]}')
print()

#Adicionando uma nota de quimica para o Pedro
alunos['Pedro']['quimica']= 8.8
print(f'Nota do Pedro em Química: {alunos["Pedro"]["quimica"]}')
aluno={
    'matricula':'A12345',
    'nome':'João Silva',
    'curso':'Engenharia de Computação',
    'semestre':5,
    'cr':8.5
}
print(aluno)
aluno['hobbies']=['Leitura', 'Corrida','Xadrez']
aluno['idade']=22
print(aluno)

aluno['semestre']=6
aluno['cr']=8.7
print(aluno)


del aluno['idade']
print(aluno)
remove_hobbies=aluno.pop('hobbies')
print(f'Hobbies removidos: {remove_hobbies}')
print(aluno)
remove_item=aluno.popitem()
print(f'Item removido: {remove_item}')
print(aluno)

copia1=aluno.copy()
copia2=dict(aluno)
print(f'Cópias: \n1-{copia1} \n2-{copia2}')
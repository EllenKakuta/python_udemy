'''
Desempacotamento de Tuplas:
    Atribuindo valores de uma tupla a múltiplas variáveis: a,b,c=(1,2,3)

Exemplo prático: Gestão de Estudantes
Contexto: Imagine que você é um professor e recebe informações de um estudante em forma de tupla. Essa tupla contém o nome do estudante, sua idade e sua nota média.
Para facilitar o acesso a esses dados, você pode desempacotar a tupla em variáveis individuais.
'''
#Dados fornecidos
estudante_info=('João', 20, 85.5)
#Desempacotamento
nome, idade, nota_media = estudante_info
print(f'Nome do estudante: {nome}\nIdade: {idade}\nNota média: {nota_media}')
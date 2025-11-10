
'''
DOCUMENTAÇÃO E ANOTAÇÕES DE FUNÇÕES
-> Docstrings
-> Anotações de tipo (Type Hints)

1- Docstrings:
    São usadas para documentar especificamente o que uma funçção faz, seus parâmetros e o que ela retorna. Eles são colocados logo após definição da função, antes do código da função começar entre 3 aspas.
'''
#1- Docstrings
def somar(a,b):
    '''
    Função que retorna a soma de dois números

    Parâmetros:
    a (int ou float): Primeiro número
    b (int ou float): Segundo número

    Retorna:
    int ou float: a Soma de a e b.
    '''
    return a+b

print(somar.__doc__)
print(somar(3,4))
#-----------------------------------------------------------------------------------------------------------------

#2- Anotações de tipo (Type Hints)
'''
São usadas para indicar os tipos esperados dos argumentos e o tipo de retoro de uma função. Elas não causam nenhuma verificação de tipo em tempo de execução, mas são úteis para documentação e ferramentas de verificação estática de tipo como mypy.
'''
def multiplicar(a:int, b:int) -> int:
    return a*b
print(multiplicar(4,5))

'''
No exemplo acima, as anotações a: int e b: int indicam que os parâmetros a e b devem ser inteiros. A anotação -> int indica que a função retorna um inteiro.
A combinação de docstrings e anotações de tipo pode tornar o código Python mais legível e manutenível, pois fornece informações claras sobre a função, seus argumentos e retornos.
'''
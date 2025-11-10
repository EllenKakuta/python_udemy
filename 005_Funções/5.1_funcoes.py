'''
Em programação, uma função é um bloco de código que realiza uma tarefa específica e pode ser executado várias vezes em diferentes partes do programa. As funções ajudam a organizar e modularizar o código, tornando-o mais legível, reutilizável e fácil de manter.
'''
def soma(a,b):
    return a+b

resultado=soma(4,5)
print(resultado)
#--------------------------------------------------------------------------------------------------------------------------------------

def soma(a,b):
    return a+b
numero1=int(input(f'Digite o primeiro número: '))
numero2=int(input(f'Digite o segundo número: '))
resultado= soma(numero1,numero2)
print(f'A soma é {resultado}')
#--------------------------------------------------------------------------------------------------------------------------------------

#Parâmetros e argumentos em uma função
def saudacao(nome):
    #Função que exibe uma saudação personalizada
    print(f'Olá, {nome}! Bem vindo(a)')
#Argumento passado para função
nome_usuario='João'
#Chamada da função com o argumento
saudacao(nome_usuario)
#--------------------------------------------------------------------------------------------------------------------------------------

#ARGUMENTOS CHAMADOS DEFAULT E NON-DEFAULT
'''
Em Python, ao definir uma função, você pode atribuir valores padrão aos parâmetros da função. Esses valores padrão são chamados de 'argumentos default'(padrão) e permitem que você chame a função sem precisar fornecer valores para esses parâmetros, pois eles ja têm um valor pré-definido
Por outro lado, os 'argumentos non-default'(não padrão) são aqueles que não possuem um valor padrão atribuído na definição da função e, portanto, precisam ser fornecidos como argumentos quando a função é chamada
'''
def exibir_informacoes (nome, idade, cidade='Desconhecida'):
    #Função que exibe informações pessoais
    print(f'Nome: {nome}')
    print(f'Idade: {idade}')
    print(f'Cidade: {cidade}')

#Argumentos SEM valores default
exibir_informacoes('João', 25, 'São Paulo')

#Argumentos COM valor default
exibir_informacoes('Maria', 30)
#--------------------------------------------------------------------------------------------------------------------------------------

#Exemplo com print()
# def saudacao(nome):
#     print(f'Olá {nome}! Bem vindo(a) ao nosso programa')
# saudacao('João')

# #Exemplo com return
# def soma(a, b):
#     return a+b
# resultado=soma(3,4)
# print(f'O resultado da soma é {resultado}')
#--------------------------------------------------------------------------------------------------------------------------------------

#VÁRIOS ARGUMENTOS *ARGS COM NÚMEROS
'''
Parâmetro especial *args, que permite receber um número variável de argumentos numéricos. 
Dentro da função, os argumentos são tratados como tupla
'''
def soma(*args):
    #Função que retorna a soma de vários números
    resultado=sum(args)
    return resultado
total=soma(2,4,6,8,10)
print(f'A soma dos numeros é {total}')
#Dessa forma a função soma() é capaz de lidar com qualquer quantidade de argumentos numéricos e retorna a soma total desses números
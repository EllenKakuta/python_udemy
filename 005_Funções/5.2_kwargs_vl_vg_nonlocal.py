#VÁRIOS ARGUMENTOS XARGS NOEMANDO PARÂMETROS
#FUNÇÃO QUE RECEBE VÁRIOS ARGUMENTOS NOMEADOS USANDO **kwargs

'''
Em Python, **kwargs é um parâmetro especial usado em definições de função para capturar argumentos nomeados extras passados para a função.
O termo 'kwargs' é um convenção comumente usada, mas o nome em si pode ser qualquer outro desde que seja precedido por dois asteriscos (**)

O parâmetro **kwargs permite que uma função aceite um número variável de argumentos nomeados adicionais. Os argumentos nomeados extras são passados para a função como um dicionário, onde as chaves são os nomes dos argumentos e os valores são is valores atribuídos a esses argumentos.
'''

def exibir_informacoes(**kwargs):
    #Função que exibe informações pessoais
    for chave,valor in kwargs.items():
        print(f'{chave}: {str(valor)}')

exibir_informacoes(nome='João', idade=21, cidade='São Paulo', sexo='Masculino')
#-----------------------------------------------------------------------------------------------------------------------------------------


'''
Escopo de variáveis
-> Variáveis locais vs. globais
-> Uso do global
-> Uso do nonlocal (em funções aninhadas)

Variáveis Locais vs. Globais
Uma variável definida denro de uma função é chamada variável local, enquanto uma definida fora de todas as funções é chamada de variável global

'''
#Definindo uma variável global fora de qualquer função
variavel_global='Eu sou uma variável global.'
def funcao_exemplo():
    global variavel_global #Devido a essa linha é possível alterar a varivel global nessa função, pois ela foi migrada
    #Criando uma variável local dentro da função
    variavel_local='Eu sou uma variável local.'
    #Imprimindo a variável local
    print(variavel_local)
    #Imprimindo a variável global dentro da unfção(é possível acessá-la, mas para modificá-la, precisamos usar a plavra chave 'global')
    print(variavel_global)
    variavel_global='Oi'#Alterando a variável global
    print(variavel_global)
funcao_exemplo()
# print(variavel_local) - Não é possível pois a variável foi criada dentro da função
#-----------------------------------------------------------------------------------------------------------------------------------------

'''
Uso do global
Para modificar uma variável global dentro de uma função, você precisa usar a palavra-chave global

'''
#Defininfo uma variável global chamada 'contador' e inicializando com 0
contador=0

def incrementar_contador():
    #Informando a função que vamos usar a variável global 'contador' e não uma variável local
    global contador
    #Incrementando o valor da variável global 'contador'
    contador+=1
    #Imprimindo o valor atualizado de 'contador'
    print(contador)

#Chamando a função 'incrementar_contador' pela primeira vez
#Isso incrementa 'contador' para 1 e imprime o valor
incrementar_contador() #Imprime 1
#Agora, 'contador' é incrementado para 2 e o novo valor é impresso
incrementar_contador() #Imprime 2
#-----------------------------------------------------------------------------------------------------------------------------------------

'''
Uso do nonlocal (em funções aninhadas)
A palavra-chave nonlocal é usada para trabalhar com variáveis em um escopo mais próximo, mas não global, como em funções aninhadas
'''
print('\n--------------------------------------------\n')
def funcao_externa():
    #Criando uma variável 'variavel_externa' dentro do escopo da 'funcao_externa'
    variavel_externa='Eu sou externa'
    print(variavel_externa)
    #Definindo uma função aninhada chamada 'funcao_interna' dentro de 'funcao_externa'
    def funcao_interna():
        #Usando a palavra-chave 'nonlocal' para identificar que queremos modificar a 'variavel_externa' do escopo imediatamente superior, ou seja, da 'funcao_externa'
        nonlocal variavel_externa
        #Modificando a 'variavel_externa'
        variavel_externa='Eu fui modificada pela função interna'
        #Imprimindo a 'variavel_externa' após modificá-la
        print(variavel_externa)
    #Chamando a 'funcao_interna' dentro da 'funcao_externa', que por sua vez modifica a imprime a 'variavel_externa'
    funcao_interna()
    #Imprimindo a 'variavel_externa' após a 'funcao_interna' ter sido chamada e ter modificado seu valor
    print(variavel_externa)
#Chamando a função 'funcao_externa' para executar o fluxo acima
funcao_externa()

'''
No exemplo acima, a função funcao_interna modifica a variavel_externa da função funcao_externa usando a palavra-chave nonlocal

Caso não fosse usada, ocorreria um erro, pois estaria tentando modificar uma variável local que não foi definida na função interna
'''
#-----------------------------------------------------------------------------------------------------------------------------------------
#-----------------------------------------------------------------------------------------------------------------------------------------

'''
Funções como Objetos de Primeira Classe
-> Atribuindo funções a variáveis
-> Passando funções como argumentos
-> Retornando funções de outras funções

Funções são objetos de primeira classe. Isso significa que elas podem ser tratadas como qualquer outro objeto, como strings, listas ou até mesmo classes.
Aqui estão exemplos dos três casos mencionados:
'''
#Atribuindo funções a variáveis

#Definindo uma função simples
def saudacao():
    return 'Olá, mundo!'
#Atribuindo a função à variável 'cumprimentar'
cumprimentar=saudacao
#Chamando a função através da variável
print(cumprimentar()) #Saída: Olá, mundo!
#-----------------------------------------------------------------------------------------------------------------------------------------

#Passando funções como argumentos

#Definindo duas funções simples
def saudacao_nome(nome):
    return f'Olá, {nome}'

def cumprimentar(funcao, nome):
    return funcao(nome)
#Usando a função 'cumprimentar' e passando 'saudacao_nome' como argumento
print(cumprimentar(saudacao_nome,'Alice'))#Saída: Olá, Alice!
#-----------------------------------------------------------------------------------------------------------------------------------------

#Retornando funções de outras funções

#Definindo uma função que retorna outra função
def nivel_saudacao(nivel):
    def saudacao_basica():
        return 'Oi!'
    def saudacao_avancada():
        return 'Olá, como você está?'
    if nivel == 'basico':
        return saudacao_basica()
    else:
        return saudacao_avancada()
#Chamando a função 'nivel_saudacao' que retorna uma função, e depois chamando a função retornada
cumprimento= nivel_saudacao('basico')
print(cumprimento)#Saída: Oi"

cumprimento=nivel_saudacao('avancado')
print(cumprimento)#Saída: Olá, como você está?
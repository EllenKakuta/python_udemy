'''
FUNÇÕES ANÔNIMAS (LAMBDA)
-> Definição e uso
-> Limitações em relação às funções regulares

Funções lambda são funções anônimas de pequena extensão. Ao contrário de uma função definida com def, a função lambda pode ter apenas uma expressão e retorna implicitamente o resultado dessa expressão. Ela é frequentemente usada para pequenas operações que são convenientes de se definir sem nomear uma função completa.

'''
#EXEMPLO PRÁTICO 1: DEFINIÇÃO E USO
#FUNÇÃO REGULAR PARA DOBRAR UM NÚMERO

def dobrar(n):
    return n*2
print(f'Função regular: {dobrar(5)}') #Saída 10

#FUNÇÃO LAMBDA PARA DOBRAR UM NÚMERO
dobrar_com_lambda=lambda n:n*2
print(f'Função lambda: {dobrar_com_lambda(5)}')#Saída 10
#-----------------------------------------------------------------------------------------------------------------------------------


#EXEMPLO 2: LIMITAÇÕES
#EXPRESSIVIDADE
#FUNÇÃO REGULAR PARA CLASSIFICAR NÚMEROS: 
def classificar_numero(n):
    if n<0:
        return 'Negativo'
    elif n==0:
        return 'Zero'
    else:
        return 'Positivo'
print(f'{classificar_numero(-4)}')#Saída: Negativo


#TENTATIVA DE FUNÇÃO LAMBDA PARA CLASSIFICAR NÚMEROS (MENOS CLARA)
classificar_numero_lambda= lambda n:'Negativo' if n<0 else ('Zero' if n==0 else'Positivo') 
print(classificar_numero_lambda(10))
#-----------------------------------------------------------------------------------------------------------------------------------

'''
NOMEAÇÃO
Sem atribuir a função lambda a uma variável, ela permanece anônima. 
Você pode usá-la por exemplo, em funções como sorted

Ordenar uma lista de strings pelo comprimento usando função lambda:
'''
lista=['maçã', 'banana', 'cereja', 'damasco']
#FUNÇÃO LAMBDA COM O SORTED
'''
Exemplo com sorted:
Suponha que você tenha uma lista de tuplas representando pessoas e suas idades, e você queira classificá-las pela idade:
'''
pessoas=[('João', 35),('Maria',25),('Pedro',40)]
pessoas_ordenadas=sorted(pessoas,key=lambda x:x[1])
print(pessoas_ordenadas) #Saída [('Maria', 25), ('João', 35), ('Pedro', 40)]
#NO EXEMPLO ACIMA, ESTAMOS USANDO A FUNÇÃO LAMBDA PARA ESPECIFICAR QUE QUEREMOS ORDENAR AS TUPLAS PELA IDADE (ÍNDICE 1)

'''
sorted(): É uma função built-in do Python que retorna uma nova lista contendo todos os itens da lista original em ordem crescente.

Uma função built-in é uma função que já vem incluída no núcleo Python, de modo que não é necessário importar nenhum módulo ou pacote adicional para usá-la. Essas funções estão sempre disponíveis no namespace principal e ajudam a realizar tarefas comuns sem a necessidade de escrever código extra.

pessoas: É uma lista que você deseja ordenar. No exemplo fornecido, pessoas é uma lista de tuplas onde cada tupla contéum um nome e uma idade.

key= É um argumento opcional que você pode passar para a função sorted(). Ele espera uma função que pode aceitar um item da lista( neste caso, uma tupla) e retornar um valor que será usado para ordenar a lista

lambda x: x[1]: Esta é uma função lambda que aceita uma tupla x e retorna o segundo item da tupla (ou seja, x[1]). Neste contexto, isso significa que estamos pegando a idade de cada tupla. A função sorted() usará essas idades para ordenar a lista de tuplas
'''

'''
RESTRIÇÃO DE ESCOPO

Vamos considerar um exemplo em que tentamos modificar uma variável global usando global em uma função lambda, mas não podemos.

'''
#FUNÇÃO REGULAR MODIFICANDO UMA VARIÁVEL GLOBAL:
contador=0

def aumentar_contador():
    global contador 
    contador +=1
aumentar_contador()
print(contador)
aumentar_contador()
print(contador)
aumentar_contador()
print(contador)

# aumentar_contador= lambda: global contador; contador +=1
#Tentativa de função lambda modificando uma variável global (Isso causará um erro)

#Esses exemplos práticos ajudam a entender a versatilidade e as limitações das funções lambda em comparação com as funções regulares. 
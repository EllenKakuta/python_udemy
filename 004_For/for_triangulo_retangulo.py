#CRIANDO UM RETÂNGULO COM LOOPS FOR

largura=5 #Define a largura do retângulo
altura=3 #Define a altura do retângulo
for a in range(altura): #Loop para iterar pelas linhas do retângulo
    for l in range(largura): #Loop para iterar pelas colunas do retângulo
        print(f'*',end=' ') #imprime o caractere '*' e um espaço na mesma linha
    print()#Avança para a próxima linha após imprimir uma linha completa
#-----------------------------------------------------------------------------------------------------------------------


#CRIANDO TRIÂNGULO COM LOOPS FOR
altura=8
for a in range(altura):
    espacos=altura-a-1
    asteriscos=2*a+1
    print(' '* espacos + '*' * asteriscos)

'''
altura: é o valor definido anteriormente, representando a altura do triângulo

a= é o contador do loop for, que varia de 0 até o valor da altura - 1. Ou seja, 'a' representa o número da linha atual sendo construída do triângulo

espacos: é a variável que irá armazenar a quantidade de espaços que serão inseridos no início de cada linha do triângulo

fórmula altura - a - 1:

O valor de a começa em 0 e aumenta em cada iteração até altura -1. Isso significa que na primeira iteração (a=0), estamos construindo a linha de número 1 do triângulo, na segunda iteração (a=1), a linha de número 2 e assim por diante.

Para cada linha sendo construída, queremos adicionar espaços no início para criar o efeito de triangularização. A quantidade de espaços em cada linha depende da posição da linha em relação ao topo do triângulo. Ou seja, quanto mais perto do topo, mais espaços precisamos adicionar

Para entender como a fórmula altura - a - 1 funciona, vamos considerar o exemplo com altura=5

Para a primeira linha (a=0), temos: espacos= 5 - 0 - 1 = 4. Isso significa que devemos adicionar 4 espaços antes do primeiro asterisco na primeira linha

Para segunda linha (a=1), temos: espacos= 5 - 1 - 1 = 3. Nesse caso, adicionamos 3 espaços antes do primeiro asterisco na segunda linha

A terceira linha (a=2), temos: espacos= 5 - 2 - 1 = 2. Adicionamos 2 espaços antes do primeiro asterisco na terceira linha

E assim por diante..

À medida que o valor de 'a' aumenta, a quantidade de espaços diminui, pois estamos construindo linhas mais próximas da base do triângulo


-> asteriscos= 2 * a + 1
Essa linha é responsável por calcular a quantidade de asteriscos que devem ser inseridos em cada linha do triângulo. O valor de 'a' é usado para calcular o número de asteriscos, seguindo uma sequência de números ímpares. Quando 'a' é 0, asteriscos é igual a 1, quando 'a' é 1, asteriscos é igual a 3, quando 'a' é 2, asteriscos é igual a 5 e assim por diante
'''
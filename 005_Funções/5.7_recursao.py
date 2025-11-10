'''
RECURSÃO
-> Funções que chamam a si mesmas.
-> Problemas clássicos, como o cálculo fatorial
-> Riscos e limitações da recursão em Python
'''
#1- Funções que chamam a sim mesmas

def contar_regressivamente(n):
    if n>0:
        print(n)
        contar_regressivamente(n-1) #chama a função passando n-1 como argumento (recursividade)
contar_regressivamente(5)
#----------------------------------------------------------------------------------------------------------------------

#2- Problemas clássicos, como o cálculo fatorial
def fatorial(n):
    if n ==0:
        return 1
    else:
        return n*fatorial(n-1) # n é multiplicado pelo fatorial de n-1 (chamada recursiva)
print(fatorial(5))
#----------------------------------------------------------------------------------------------------------------------

#3-Riscos e limitações da recursão em Python
def recursao_infinita(n):
    print(n)
    return recursao_infinita(n+1)

# recursao_infinita(1) -> LOOP INFINITO
'''
A recursão tem seus riscos e limitações. Uma delas é a 'RecursionError', que ocorre quando a profundidade máxima da recursão é atingida. Por padrão, Python tem uma profundidade máxima de recursão de 1000 chamadas
É importante utilizar recursão com cuidado e garantir que haja um caso base para interromper a recursão e evitar loops infinitos ou estouro da pilha.
'''
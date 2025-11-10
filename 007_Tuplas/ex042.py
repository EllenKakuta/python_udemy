'''
Exercício: Manipulando Sequências de Números
Contexto: Você está trabalhando com sequências de números em um software de análise. Para isso, você utiliza tuplas, uma vez que as sequeências são fixas e não precisam de alterações. Contudo, existem algumas operações com as sequÊncias que você precisa realizar para obter novos conjuntos de dados.
Objetivo: Utilize operações com tuplas para manipular a analisar sequências de números.
Instruções:
    Concatenação de sequências:
        Você possui duas sequências: A=(1,2) e B=(3,4)
        Crie uma nova sequência C combinando as sequências A e B
    Repetição de sequências:
        Repetir a sequência A três vezes para criar uma nova sequência D.
        Faça essa operação e registre o resultado em D.
    Análise de elementos em sequência:
        Utilizando a sequência E=(1,2,3,4,1,2,1,2), verifique se o número 2 está presente
'''
seq_a=(1,2)
seq_b=(3,4)
seq_c= seq_a + seq_b
print(f'{seq_c}')
seq_d= seq_a * 3
print(f'{seq_d}')
seq_e=(1,2,3,4,1,2,1,2)
analise= 2 in seq_e
print(f'{analise}')
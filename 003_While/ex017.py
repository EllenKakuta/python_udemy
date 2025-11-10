'''
Exercício: Soma dos primeiros números ímpares
Seu objetivo neste exercício é calcular a soma dos primeiros n números ímpares utilizando um loop while.
Instruções:
Você já possui uma variável chamada n, que determina quantos dos primeiros números ímpares você deseja somar.
Inicie com três variáveis:
contador com valor 0, que servirá para contar quantos números ímpares já foram somados.
soma também com valor 0, que armazenará a soma total dos números ímpares.
numero_impar_atual com valor 1, que representará o número ímpar atual a ser somado à variável soma.
Utilize um loop while que continue sua execução até que o valor de contador seja igual a n.
Dentro do loop:
Adicione o valor de numero_impar_atual à variável soma.
Incremente o valor de numero_impar_atual em 2, para obter o próximo número ímpar.
Incremente o contador para indicar que um número ímpar foi somado.
Ao final do loop, use a função print() para exibir o valor de soma, que conterá a soma dos primeiros n números ímpares.
Dica: Números ímpares são aqueles que não são divisíveis por 2. O próximo número ímpar sempre será 2 unidades maior que o atual.
'''
n = 3  # Altere esse valor para calcular a soma de diferentes quantidades de números ímpares

contador = 0
soma = 0
numero_impar_atual = 1

while contador <=n:
    soma+=numero_impar_atual
    numero_impar_atual+=2
    contador+=1
print(f'Valor da soma dos {n} números é {soma}')
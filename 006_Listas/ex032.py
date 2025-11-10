'''
Instruções:
1- Crie uma lista chamada cores com os seguintes elementos: 'vermelho','verde','azul','amarelo','laranja','roxo','marrom,'cinza'
2- Acesse e imprima as cores 'verde' e 'azul' usando slicing
3- Imprima duas primeiras cores da lista usando slicing
4- Imprima todas as cores a partir da cor 'amarelo' usando slicing
5- Imprima todas as cores em posições ímpares na lista (ou seja, 'vermelho','azul','laranja','marrom') usando slicing com passos
6- Inverta a ordem das cores na lista usando slicing e imprima o resultado
'''

cores=['vermelho','verde','azul','amarelo','laranja','roxo','marrom','cinza']
print(f'Lista de cores: {cores}')
print(cores[1:3])
duas_primeiras= cores[:2]
print(f'As duas primeiras cores da lista são: {duas_primeiras}')
a_partir_amarelo=cores[3:]
print(f'Cores a partir do amarelo: {a_partir_amarelo}')
impares=cores[0::2]
print(f'As cores nas posições ímpares são: {impares}')
inverso=cores[::-1]
print(f'A lista de cores inversa é: {inverso}')
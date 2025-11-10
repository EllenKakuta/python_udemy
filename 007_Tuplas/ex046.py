'''
Exercício: Comparação de Tuplas

Dadas as seguintes tuplas:
t1=(3,5)
t2=(3,4,10)
t3=(3,6)
t4=(2,100)
t5=(3,5)
Responda as seguintes questões:
- Qual é maior: t1 ou t2?
- t3 é maior que t1?
- Compare t4 e t1. Qual é menor?
- t1 e t5 são iguais?
'''

t1=(3,5)
t2=(3,4,10)
t3=(3,6)
t4=(2,100)
t5=(3,5)

if t1 > t2:
    resposta = 't1'
else:
    resposta = 't2'
print(f'Qual é maior: t1 ou t2? {resposta}')

print(f't3 é maior que t1? {t3>t1}')

if t4 < t1:
    resposta2= 't4'
else:
    resposta2= 't1'
print(f'Compare t4 e t1. Qual é menor? {resposta2}')

print(f't1 e t5 são iguais? {t1==t5}')
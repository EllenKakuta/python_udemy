#WHILE USANDO CONDIÇÃO COMPLEXA 

# x,y=5,15
# while x<10 and y>10:
#     print(f'x: {x}, y: {y}')
#     x+=1
#     y-=1
# print(f'Loop concluído')
# print(f'Valores finais de x:{x} e y:{y}')
#-------------------------------------------------------------------------------------------------------------------

numero_secreto1=7
numero_secreto2=3
tentativas=5
adivinhou1=False
adivinhou2=False

while tentativas>0 and (not adivinhou1 or not adivinhou2):
    print(f'Tentativas restantes: {tentativas}')
    palpite1=int(input(f'Adivinhe o primeiro número secreto (1-10): '))
    palpite2=int(input(f'Adivinhe o primeiro número secreto (1-10): '))

    if palpite1==numero_secreto1:
        print(f'Você adivinhou o primeiro número!')
        adivinhou1=True
    if palpite2==numero_secreto2:
        print(f'Você adivinhou o segundo número!')
        adivinhou2=True
    if not adivinhou1 or not adivinhou2:
        print(f'Tente novamente')
        tentativas -=1

if adivinhou1 and adivinhou2:
    print(f'Parabéns! Você adivinhou ambos os números!')
else:
    print(f'Você não conseguiu adivinhar os números, eles eram {numero_secreto1} e {numero_secreto2}')
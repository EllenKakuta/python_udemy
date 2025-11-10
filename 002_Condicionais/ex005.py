numero_secreto=7
numero_solicitado=int(input(f'Qual é o número secreto entre 1 e 10?: '))
if numero_solicitado==numero_secreto:
    print('Parabéns, você acertou!')
else:
    print('Ops! Não foi dessa vez..')
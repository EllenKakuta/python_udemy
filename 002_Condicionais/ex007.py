nota=float(input(f'Informe a nota do estudante (entre 0 e 100): '))
if nota >=90 and nota<=100:
    print('Excelente')
elif nota >=70 and nota <90:
    print('Bom')
elif nota >=50 and nota<70:
    print('Satisfatório')
elif nota >=0 and nota<50:
    print('Insuficiente')
else:
    print('Nota inexistente')
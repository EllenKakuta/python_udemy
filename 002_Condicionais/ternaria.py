'''
Condição ternária
Condicional que faz de forma concisa em uma única linha. Isso pode ser útil para tornar o código mais compacto, mas deve ser usado com cuidado para não comprometer a legibilidade

'''
age=17
status='adulto' if age>=18 else 'menor de idade'
print(status)

numero=int(input('Informe um número: '))
classificacao= 'PAR' if numero%2==0 else'ÍMPAR'
print(f'O número informado é {classificacao}')

score=int(input(f'Informe o valor da sua pontuação: '))
status='baixa' if score<50 else'média'if score <80  else 'alta'
print(f'Sua pontuação está {status}')
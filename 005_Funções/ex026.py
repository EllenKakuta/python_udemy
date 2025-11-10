#CALCULADORA SIMPLES COM FUNÇÕES

def adicionar(a,b):
    return a+b

def subtrair(a,b):
    return a-b

def multiplicar(a,b):
    return a*b

def dividir(a,b):
    return a/b

n1=float(input('Informe o primeiro número: '))
n2=float(input('Informe o segundo número: '))
escolha=input(f'Escolha uma operação (adicionar, subtrair, multiplicar e dividir): ').lower().strip()

if escolha=='adicionar':
    resultado=adicionar(n1,n2)
elif escolha=='subtrair':
    resultado=subtrair(n1,n2)
elif escolha=='multiplicar':
    resultado=multiplicar(n1,n2)
elif escolha=='dividir':
    resultado=dividir(n1,n2)
else:
    print('Informação inválida')
    
print(f'Resultado: {resultado}')

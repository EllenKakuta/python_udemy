#FÁBRICA DE FUNÇÕES DE OPERAÇÕES MATEMÁTICAS
#- Escreva uma função chamada fábrida_de_operacoes que aceie uma string: 'soma', 'subtracao', 'multiplicacao' ou 'divisao'
#- Dependendo do argumento fornecido, sua função deve retornar uma das operações matemáticas. Por exemplo, se o argumento for 'soma', a funçção retornada deve ser capaz de somar dois números
#- Se a operação não for reconhecida, retorne uma função que imprima 'operação não suportada'

#Defafio Extra:
#Adapte a fábrica para aceitar operações co mais de dois números. Por exemplo, a operação de soma deve ser capaz de somar 3,4 ou mais números de uma vez.
#Dica: Utilize argumentos variáveis (*args) para essa adaptação


def fabrica_de_operacoes(operacao):
    def soma(*args):
        return sum(args)
    def subtrai(*args):
        resultado=args[0]
        for a in args[1:]:
            resultado-=a
        return resultado   
    def multiplica(*args):
        resultado=1
        for a in args:
            resultado*=a
        return resultado
    def divide(*args):
        resultado=args[0]
        for a in args[1:]:
            if a==0:
                raise ValueError ('Não divisível por ZERO')
            resultado/=a
        return resultado
    
    if operacao =='somar':
        return soma
    elif operacao=='subtrair':
        return subtrai
    elif operacao=='multiplicar':
        return multiplica
    elif operacao=='dividir':
        return divide
    else:
        def invalido(*args):
            return('Operação escolhida inválida')  
    return invalido

escolha=fabrica_de_operacoes(input('Informe a operação desejada (somar, subtrair, multiplicar, dividir): ').lower().strip())
numeros=list(map(float,input('Informe os números desejados separados por espaços: ').split()))
print(f'O resultado da operação desejada é: {escolha(*numeros)}')

    

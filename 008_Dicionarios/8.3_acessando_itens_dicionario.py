'''
Acessando itens do dicionário
    Acessando valores usando chaves
    Método get()
    Verificando a existência de uma chave
'''
smartphone={'marca':'Apple', 'modelo':'iPhone 12','cor':'Azul','capacidade':'128GB','sistema':'iOS'}
#1- MÉTODO DIRETO
print('Marca:',smartphone['marca'])
# Se tentarmos acessar uma chave que não existe, receberemos um erro. Por exemplo, tentar acessar smartphone['camera'] lançaria um KeyError
#-------------------------------------------------------------------------------------------------------------------------------------------

#2- MÉTODO GET()
print('Modelo:',smartphone.get('modelo'))
# Se tentarmos acessar uma chave que não existe usando get(), ele retorna None por padrão. Porém, podemos especificar um valor padrão para ser retornado.
print(f'Câmera:',smartphone.get('camera','Informação não disponível'))
#-------------------------------------------------------------------------------------------------------------------------------------------

#3- Verificando a existência de uma chave
if 'sistema' in smartphone:
    print('O smartphone roda no sistema:', smartphone['sistema'])
else:
    print(f'Sistema operacional não especificado')

if 'camera' in smartphone:
    print('O smartphone roda no sistema:', smartphone['camera'])
else:
    print(f'Informações da câmera não disponível')
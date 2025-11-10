valor=float(input('Informe o valor da compra: R$'))

if valor>1000:
    desconto=(valor*20)/100
    print('Você recebeu 20% de desconto')
elif valor >=500 and valor<=1000:
    desconto=(valor*10)/100
    print('Você recebeu 10% de desconto')
else:
    desconto = 0
    print(f'Essa compra não gerou desconto')
final=valor-desconto
print(f'Valor do desconto R${desconto:.2f}')
print(f'Valor final da compra R${final:.2f}')
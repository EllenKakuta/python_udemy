vendas={
    'janeiro':120,
    'fevereiro':150,
    'março':80,
    'abril':190,
    'maio':210
}

print(f'Meses de vendas registradas: ')
for mes in vendas:
    print(mes)

print()
#-------------------------------------------------------------------------------------------------------------------------------------------
total=0
vendas_baixas=float('inf')
mes_vendas_baixas=''
for venda in vendas.values():
    total += venda
    if venda < vendas_baixas:
        vendas_baixas=venda
for mes, venda in vendas.items():
    if venda == vendas_baixas:
        mes_vendas_baixas=mes
        break
    
print(f'Total de vendas nos 5 meses: {total}')
print(f'Mês com vendas mais baixas foi {mes_vendas_baixas}, com {vendas_baixas} livros vendidos')
print()
#-------------------------------------------------------------------------------------------------------------------------------------------
for mes, venda in vendas.items():
    print(f'Em {mes}, {venda} livros foram vendidos')
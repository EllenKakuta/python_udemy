estacionamento={
    'A1':{
        'marca':'Toyota',
        'modelo':'Corolla',
        'dono':'Sr. Silva'
    },
    'B2':{
        'marca':'Honda',
        'modelo':'Civic',
        'dono':'Dona Maria'
    },
    'C3':{
        'marca':'Ford',
        'modelo':'Mustang',
        'dono':'Sr. Jorge'
    }
}

print(f'Modelo do carro estacionado na vaga B2: {estacionamento["B2"]["modelo"]}')

estacionamento['A1']['dono']='Sra Lucia'
print(estacionamento['A1']['dono'])
estacionamento['D4']={
    'marca':'Chevrolet',
    'modelo':'Onix',
    'dono':'Sr. Roberto'
}

print(estacionamento)

for vaga, carro in estacionamento.items():
    if carro['dono']=='Sra Lucia':
        print(f'Marca do carro da Sra Lucia: {carro["marca"]}')
        break
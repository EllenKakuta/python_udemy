nome_completo = "Maria de Freitas Cardoso"

# 1. Exiba o nome do usuário em letras maiúsculas
nome_maiusculas=nome_completo.upper()
print(f'Nome com letras maiúsculas: {nome_maiusculas}')

# 2. Exiba o nome do usuário em letras minúsculas
nome_minusculas=nome_completo.lower()
print(f'Nome com letras minúsculas: {nome_minusculas}')

# 3. Conte e exiba quantas letras (sem considerar espaços) o nome do usuário tem
# print(len(nome_completo))
separa=nome_completo.split()
unifica=''.join(separa)
quantidade_letras=len(unifica)
print(f'Quantidade de letras sem espaço: {quantidade_letras}')

# 4. Exiba o primeiro nome do usuário
print(f'Primeiro nome do usuário: {separa[0]}')


# 5. Exiba o último nome do usuário
print(f'Último nome do usuário: {separa[-1]}')
frase='Python é uma linguagem de programação poderosa e versátil.'
print(f'A frase tem: {len(frase)} caracteres')

palavra = frase.split()
print(f'Primeira palavra da frase: {palavra[0]}')

frase_maiuscula=frase.upper()
print(f'Frase com letras maiúsculas: {frase_maiuscula}')

frase_substituida=frase.replace('poderosa', 'incrível')
print(f'Frase com substituição: {frase_substituida}')
idade = 25  # Altere esse valor para testar diferentes faixas etárias



# Escreva sua estrutura condicional abaixo
if idade >=0 and idade <13:
    classificacao='Infantil'
elif idade >=13 and idade <18:
    classificacao='Adolescente'
elif idade >=18 and idade <60:
    classificacao='Adulto'
else:
    classificacao='Idoso'

print(f'Com {idade} anos, sua classificação etária é: {classificacao}')
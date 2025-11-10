'''
Acesso aos elementos:
    Como acessar elementos usando índices: t[0]
    Fatiamento de tuplas: t[1:3]

Exemplo prático: Agenda de contatos
Contexto: Você tem uma agenda onde armazena informações de seus contatos em tuplas. Cada tupla contém o nome do contato, o número de telefone e o endereço de e-mail.
Você deseja acessar essas informações    
'''
#1- Como acessar elementos usando índices
# Começar criando uma tupla com informações de um contato
contato=('João Silva', '123-456-7890', 'joao.silva@email.com')
# Acessando o nome:
nome=contato[0]
print(f'Nome: {nome}')
#Acessando telefone:
telefone=contato[1]
print(f'Telefone: {telefone}')
#-------------------------------------------------------------------------------------------------------------------------------------------

#2- Fatiamento de tuplas:
# Imagine agora que você quer mostrar o nome e o número de telefone, omitindo o e-mail
info_relevante=contato[:2]
print(f'Informações Relevantes: {info_relevante}')
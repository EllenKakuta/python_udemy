'''
Dicionários e funções
    Passando dicionários como argumentos para funções
    Retornando dicionários de funções

'''
'''
Exemplo prático
Criação de um sistema simples de gestão de perfis de usuários:
1- Passando dicionários como argumentos para funções:
Imagine que temos um dicionário representando um perfil de usuário e queremos exibir esse perfil
2- Retornando dicionários de funções:
Criar uma função que pode criar um novo perfil de usuário com base em informações fornecidas
Definição do dicionário do perfil do usuário
Iniciando um dicionário chamado 'usuário'
'''
usuario={
    'nome':'João',
    'idade':25,
    'email':'joao@email.com'
}

def exibir_perfil(perfil):
    for chave, valor in perfil.items():
        print(f'{chave.title()}:{valor}')

exibir_perfil(usuario)

#2- Retornando dicionários de funções:
def criar_perfil(nome,idade,email):
    return{
        'nome':nome,
        'idade':idade,
        'email':email
    }

novo_usuario=criar_perfil('Ana',30,'ana@email.com')
exibir_perfil(novo_usuario)
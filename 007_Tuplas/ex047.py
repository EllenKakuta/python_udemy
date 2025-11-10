'''
Exercício: Diferenças entre Listas e Tuplas
Contexto: Você é o arquiteto de software de uma startup de turismo. Seu software precisa lidar com informações sobre destinos turísticos e os feedbacks dos usuários sobre esses destinos.
Tarefas:
1- Destinos turísticos: Cada destino turístico tem informações fixas como nome, país e um código identificador único. Essas informações não mudam. Crie uma representação adequada para um destino turístico no sistema.
2- Feedbacks dos usuários: Os usuários do sistema podem adicionar feedbacks sobre os destinos visitados. Estes feedbacks são dinâmicos, já que os usuários podem adicionar, editar ou deletar seus comentários. Crie uma representação adequada para armazenar feedbacks de um destino turístico.

'''
destino_turistico=('Torre Eiffel', 'França', 'FR-001')
print(destino_turistico)

feedback_torre_eiffel = [
    'Maravilhoso!',
    'A vista é espetacular.',
    'Muito lotado durante a temporada alta'
]
print(feedback_torre_eiffel)
feedback_torre_eiffel.append('Sensacional!!')
print(feedback_torre_eiffel)
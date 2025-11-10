'''
Criação de Tuplas:
    1-Como criar uma tupa usando parênteses: t=(1,2,3)
    2-Tupla com um único elemento: t=(1)
    3-Tupla sem parênteses: t=1,2,3
    4-Uso da função tuple(): t=tuple([1,2,3])

Vamos criar um exemplo prático relacionado ao planejamento de viagens.
  -  Planejando uma Viagem
        Imagine que você está planejando uma viagem e deseja armazenar informações sobre diferentes cidades que deseja visitar, como o nome da cidade, o país e o número estimado de dias que planeja ficar
'''
#1- Como criar uma tupa usando parênteses
#Você deseja visitar Paris por 5 dias
destino=('Paris', 'França', 5)
print(destino) #saída: ('Paris', 'França', 5)
#-------------------------------------------------------------------------------------------------------------------------------------------

#2-Tupla com um único elemento
# Supomos que você só saiba o nome da cidade por enquanto e ainda não decidiu por quanto tempo ficará ou até mesmo em qual país está localizada. Então, cria-se uma tupla com apenas um elemento
destino_indefinido=('Kyoto',)
print(destino_indefinido) #saída: ('Kyoto',)
#-------------------------------------------------------------------------------------------------------------------------------------------

#3-Tupla sem parênteses
# Você decide visitar Roma na Itália por 4 dias, e decide usar uma sintaxe simplificada para criar uma tupla
destino2='Roma', 'Itália', 4
print(destino2) #saída: ('Roma', 'Itália', 4)
#-------------------------------------------------------------------------------------------------------------------------------------------

#4-Uso da função tuple()
# Você tem uma lista de cidades dos EUA que deseja visitar, e a quantidade de dias que deseja ficar em cada uma delas. Você decide convertê-la em uma tupla para garantir que os dados não sejam modificados acidentalmente
lista_destinos_EUA= ['Nova York','EUA',7]
destino3=tuple(lista_destinos_EUA)
print(destino3) #saída: ('Nova York', 'EUA', 7)
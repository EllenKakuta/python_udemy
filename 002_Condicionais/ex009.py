vip=input('Você tem um convite VIP? [S/N] ').strip().upper()
convidado=input(f'Você está na lista de convidados? [S/N] ').strip().upper()
membro=input(f'Você é um membro do clube? [S/N] ').strip().upper()

if vip=='S' or convidado=='S' or membro=='S':
    print(f'Seja bem vindo(a) ao evento!')
else:
    print(f'Infelizmente sua entrada ao evento não foi liberada...')
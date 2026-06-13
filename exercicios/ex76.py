jogador={}
partidas=[]
jogador['nome']=input('Nome do jogador: ')
p = int(input('Número de partidas jogadas: '))
for i in range(1,p+1):
    partidas.append(int(input(f'Quantidade de gols na {i}° partida: ')))
jogador['total'] = sum(partidas)
jogador['gols']= partidas[:]
print('-'*40)
print(f'O jogador {jogador['nome']} jogou {p} partidas.')
for i, v in enumerate(jogador['gols']):
    print(f' -  Na {i+1}° partida fez: {v} gols')
print(f'No total foram {jogador['total']} gols  ')
print('-'*40)
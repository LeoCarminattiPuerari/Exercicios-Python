time=[]
jogador={}
partidas=[]
while True:
    jogador.clear()
    jogador['nome']=input('Nome do jogador: ')
    p = int(input('Número de partidas jogadas: '))
    partidas.clear()
    for i in range(1,p+1):
        partidas.append(int(input(f'Quantidade de gols na {i}° partida: ')))
    jogador['total'] = sum(partidas)
    jogador['gols']= partidas[:]
    time.append(jogador.copy())
    while True:
        resp=input('Quer adcionar mais jogadores? s/n  ').lower()[0]
        if resp in 'sn':
            break
        print('ERRO! resposta deve ser s ou n ')
    if resp in ('n','nao','não'):
        break
print('-'*40)
print('cod ', end='')
for i in jogador.keys():
    print(f'{i:<15}', end='')
print()
print('-'*40)
for k, v in enumerate(time):
    print(f'{k:>3} ',end='')
    for d in v.values():
        print(f'{str(d):<15}',end='')
    print()
print('-'*40)
while True:
    busca=int(input('Mostrar dados de qual jogador? (999 para parar)  '))
    if busca == 999:
        break
    if busca>= len(time):
        print(f'Erro! Não existe esse jogador ')
    else:
        print(f' -- LEVANTAMENTO DO JOGADOR {time[busca]["nome"]}: ')
        for i, g in enumerate(time[busca]['gols']):
            print(f'      No jogo {i+1} fez {g} gols ')
    print('-'*40)
    
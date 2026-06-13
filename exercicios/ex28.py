from random import randint
from time import sleep
itens = ('Pedra', 'Papel', 'Tesoura')
computador= randint(0,2)
print('JOGO PEDRA PAPEL E TESOURA!')
print('='*50)
jogador = int(input('Qual sua escolha:\n[ 0 ] Pedra\n[ 1 ] Papel\n[ 2 ] Tesoura\n:  '))

print('JO')
sleep(1)
print('KEN')
sleep(1)
print('PO!')
sleep(1)

print('='*50)
print(f'O jogador jogou {itens[jogador]}')
print(f'O computador jogou {itens[computador]}')
print('='*50)

if (computador == 0 and jogador == 1) or (computador==1 and jogador ==2)  or (computador==2 and jogador == 0):
    print(f'{itens[computador]}\nVS\n{itens[jogador]}')
    print('\033[32mJogador VENCEU!\033[0m')
elif computador == jogador:
    print(f'{itens[computador]}\nVS\n{itens[jogador]}')
    print('\033[34mEMPATE!\033[0m')
else:
    print(f'{itens[computador]}\nVS\n{itens[jogador]}')
    print('\033[31mJogador PERDEU!\033[0m')


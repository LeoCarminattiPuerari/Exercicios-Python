from random import randint
print('BEM VINDO AO PAR OU ÍMPAR')
v=0
escolha_pc=''
while True:
    escolha=input('Par ou impar? ').lower().strip()
    if escolha == 'par':
        escolha_pc = 'impar'
        computador= randint(0,10)
        jogador= int(input('Escolha um valor de 0 a 10: '))
        soma= jogador + computador
        print(f'O computador escolheu {computador}')
        if soma % 2 == 0:
            print('Você ganhou!')
            v+=1
        else:
            print('Você perdeu!')
            break
    if escolha == 'impar':
        escolha_pc = 'par'
        computador= randint(0,10)
        jogador= int(input('Escolha um valor de 0 a 10: '))
        soma= jogador + computador
        print(f'O computador escolheu {computador}')
        if soma % 2 != 0:
            print(f'Você ganhou!')
            v+=1
        else:
            print('Você perdeu!')
            break
print(f'total de vitórias consecutivas: {v}')
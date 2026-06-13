from random import randint
escolha_pc=randint(0,10)
score=0
print(' \n=-=-= JOGO DA ADVINHAÇÃO =-=-=\n ')
escolha_you= int(input('Escolha um número entre 1 e 10:  '))
while escolha_you > int(escolha_pc):
    escolha_you=int(input('Menos...Tente de novo:  '))
    score+=1
while escolha_you < int(escolha_pc):
    escolha_you=int(input('Mais...Tente de novo:  '))
    score+=1
if escolha_you == int(escolha_pc):
    score+=1
    print(f'Você acertou! {escolha_pc} é o número correto')
    print(f'Tentativas: {score}')
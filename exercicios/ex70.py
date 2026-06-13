from time import sleep
from random import sample
print('-'*40)
print('Jogo da Mega Sena')
print('-'*40)
jogos=int(input('Quantos jogos você quer?  '))
print()
for i in range(jogos):
    jogo=sample(range(1,61),6)
    print(sorted(jogo))
    sleep(1)
print('Boa Sorte!!')
print()
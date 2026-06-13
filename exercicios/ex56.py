from random import randint
tupla=(randint(0,10), randint(0,10), randint(0,10), randint(0,10), randint(0,10))
print('Os valores sorteados foram: ',end='')
for n in tupla:
    print(f'{n}  ',end='')
print(f'\nO maior número é {max(tupla)} e o menor é {min(tupla)}')
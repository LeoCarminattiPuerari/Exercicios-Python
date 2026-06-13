import random
numeros=['0','1','2','3','4','5']
escolhido=random.choice(numeros)
escolha=input('Pensei em umm número de 0 a 5. Tente advinhar:  ')
if escolha == escolhido:
    print(f'Você acertou!! o número era {escolhido}')
elif escolha not in numeros:
    print('Número não está entre 0 e 5')
else:
    print(f'Você errou! o número era {escolhido}')
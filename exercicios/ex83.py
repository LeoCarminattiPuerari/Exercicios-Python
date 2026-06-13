from time import sleep
def maior(*num):
    cont=maior=0
    for n in num:
        print(f'{n} ', end='', flush= True)
        sleep(0.5)
        if cont==0:
            maior=n
        else:
            if n>maior:
                maior=n
        cont+=1
    print('-'*40)
    print('Analisando qual o maior número......')
    print(f'O maior número é: {maior}')

maior(1,6,987,65,323,54)
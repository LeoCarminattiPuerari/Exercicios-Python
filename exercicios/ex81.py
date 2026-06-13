from time import sleep
def contador(i,f,p):
    for n in range(i,f,p):
        print(f'{n} ', end='', flush=True)
        sleep(0.5)
    print('Fim!')

print('='*30)
contador(1,11,1)
print('='*30)
contador(10,0,-2)
print('='*30)
inicio=int(input('Inicio: '))
fim=int(input('Fim: '))
passo=int(input('Passo: '))
contador(inicio,(fim+1),passo)
print('='*30)